import React, { useState, useEffect } from 'react';
import './App.css';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [enhancedImage, setEnhancedImage] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [error, setError] = useState(null);
  const [deferredPrompt, setDeferredPrompt] = useState(null);
  const [showInstallPrompt, setShowInstallPrompt] = useState(false);

  useEffect(() => {
    // Listen for PWA install prompt
    const handler = (e) => {
      e.preventDefault();
      setDeferredPrompt(e);
      setShowInstallPrompt(true);
    };

    window.addEventListener('beforeinstallprompt', handler);

    return () => window.removeEventListener('beforeinstallprompt', handler);
  }, []);

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      setSelectedFile(file);
      setEnhancedImage(null);
      setError(null);

      // Create preview
      const reader = new FileReader();
      reader.onloadend = () => {
        setPreview(reader.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleEnhance = async () => {
    if (!selectedFile) {
      setError('Please select an image first');
      return;
    }

    setIsProcessing(true);
    setError(null);

    try {
      const formData = new FormData();
      formData.append('file', selectedFile);

      const response = await fetch('http://localhost:8000/api/enhance', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Enhancement failed');
      }

      const blob = await response.blob();
      const imageUrl = URL.createObjectURL(blob);
      setEnhancedImage(imageUrl);
    } catch (err) {
      setError(err.message || 'Failed to enhance image. Please try again.');
      console.error('Enhancement error:', err);
    } finally {
      setIsProcessing(false);
    }
  };

  const handleDownload = () => {
    if (enhancedImage) {
      const link = document.createElement('a');
      link.href = enhancedImage;
      link.download = `enhanced_${selectedFile.name}`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    }
  };

  const handleInstallClick = async () => {
    if (deferredPrompt) {
      deferredPrompt.prompt();
      const { outcome } = await deferredPrompt.userChoice;
      console.log(`User response to install prompt: ${outcome}`);
      setDeferredPrompt(null);
      setShowInstallPrompt(false);
    }
  };

  const handleReset = () => {
    setSelectedFile(null);
    setPreview(null);
    setEnhancedImage(null);
    setError(null);
  };

  return (
    <div className="app">
      <div className="stars"></div>
      <div className="stars2"></div>
      <div className="stars3"></div>

      <header className="header">
        <div className="logo">
          <span className="logo-text">LumiFix</span>
          <span className="logo-sparkle">✨</span>
        </div>
        {showInstallPrompt && (
          <button onClick={handleInstallClick} className="install-btn">
            📱 Install App
          </button>
        )}
      </header>

      <main className="container">
        <div className="hero">
          <h1 className="title">
            Transform Your Photos
            <span className="title-gradient">with AI Magic</span>
          </h1>
          <p className="subtitle">
            Restore old photos, enhance lighting, and bring clarity to your memories
          </p>
        </div>

        <div className="upload-section">
          {!preview ? (
            <label className="upload-area">
              <input
                type="file"
                accept="image/jpeg,image/jpg,image/png,image/webp"
                onChange={handleFileSelect}
                className="file-input"
              />
              <div className="upload-content">
                <div className="upload-icon">📸</div>
                <p className="upload-text">Click to upload or drag & drop</p>
                <p className="upload-hint">JPEG, PNG, WEBP up to 10MB</p>
              </div>
            </label>
          ) : (
            <div className="preview-section">
              <div className="image-container">
                <div className="image-card">
                  <div className="image-label">Original</div>
                  <img src={preview} alt="Original" className="preview-image" />
                </div>

                {enhancedImage && (
                  <div className="image-card enhanced">
                    <div className="image-label enhanced-label">Enhanced ✨</div>
                    <img src={enhancedImage} alt="Enhanced" className="preview-image" />
                  </div>
                )}
              </div>

              <div className="action-buttons">
                {!enhancedImage ? (
                  <>
                    <button
                      onClick={handleEnhance}
                      disabled={isProcessing}
                      className="enhance-btn"
                    >
                      {isProcessing ? (
                        <>
                          <span className="spinner"></span>
                          Processing...
                        </>
                      ) : (
                        <>
                          ✨ Enhance Photo
                        </>
                      )}
                    </button>
                    <button onClick={handleReset} className="reset-btn">
                      Choose Different Photo
                    </button>
                  </>
                ) : (
                  <>
                    <button onClick={handleDownload} className="download-btn">
                      ⬇️ Download Enhanced
                    </button>
                    <button onClick={handleReset} className="reset-btn">
                      Enhance Another
                    </button>
                  </>
                )}
              </div>
            </div>
          )}
        </div>

        {error && (
          <div className="error-message">
            <span className="error-icon">⚠️</span>
            {error}
          </div>
        )}

        <div className="features">
          <div className="feature">
            <div className="feature-icon">💡</div>
            <h3>Smart Lighting</h3>
            <p>Automatically adjusts brightness and contrast</p>
          </div>
          <div className="feature">
            <div className="feature-icon">🎯</div>
            <h3>Face Preserve</h3>
            <p>Enhances while keeping identity intact</p>
          </div>
          <div className="feature">
            <div className="feature-icon">🔍</div>
            <h3>Crystal Clear</h3>
            <p>Sharpens details and improves clarity</p>
          </div>
        </div>

        <footer className="footer">
          <p className="disclaimer">
            AI-Enhanced Results • Images are not stored • Privacy-First
          </p>
          <p className="copyright">
            © 2026 LumiFix • Open Source • Apache 2.0 License
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;
