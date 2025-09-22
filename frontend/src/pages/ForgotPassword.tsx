// frontend/src/pages/ForgotPassword.tsx

import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { forgotPassword } from '../services/authApi';

const ForgotPassword = () => {
  const [email, setEmail] = useState('');
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await forgotPassword(email);
      setSuccess(true);
    } catch (err: any) {
      setError('Error al solicitar recuperación de contraseña. Inténtalo nuevamente.');
    } finally {
      setLoading(false);
    }
  };

  if (success) {
    return (
      <div className="min-h-screen bg-dark text-text flex items-center justify-center p-6">
        <div className="w-full max-w-md bg-dark-light p-10 rounded-2xl shadow-2xl border border-border text-center">
          <h2 className="text-2xl font-bold text-white mb-4">📧 ¡Revisa tu email!</h2>
          <p className="text-text-secondary">
            Si tu email está registrado, recibirás un enlace para restablecer tu contraseña.
          </p>
          <button
            onClick={() => navigate('/login')}
            className="mt-6 px-6 py-2 bg-primary text-text rounded-lg hover:bg-primary/90 transition-colors"
          >
            Volver al login
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-dark text-text flex items-center justify-center p-6">
      <div className="w-full max-w-md bg-dark-light p-10 rounded-2xl shadow-2xl border border-border">
        <h1 className="text-3xl font-bold text-center text-white mb-2">¿Olvidaste tu contraseña?</h1>
        <p className="text-center text-text-secondary mb-8">
          Ingresa tu email y te enviaremos un enlace para restablecerla.
        </p>

        {error && (
          <div className="mb-6 p-3 bg-red-500/10 border border-red-500/30 text-red-300 rounded-lg text-sm">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <div className="mb-6">
            <label className="block text-sm font-medium text-text mb-2">Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="tu@email.com"
              className="w-full px-4 py-3 bg-dark border border-border rounded-lg text-text focus:outline-none focus:ring-2 focus:ring-primary"
              required
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-primary text-text font-medium rounded-lg hover:bg-primary/90 transition-colors focus:outline-none focus:ring-2 focus:ring-primary/50 disabled:opacity-50"
          >
            {loading ? 'Enviando...' : 'Enviar enlace de recuperación'}
          </button>
        </form>

        <div className="mt-8 text-center">
          <Link to="/login" className="text-primary hover:text-primary/80 font-medium">
            ← Volver al login
          </Link>
        </div>
      </div>
    </div>
  );
};

export default ForgotPassword;