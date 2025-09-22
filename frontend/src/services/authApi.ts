// frontend/src/services/authApi.ts

import { api } from './api';

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user: {
    id: number;
    username: string;
    email: string;
    role_id: number;
  };
}

export interface RegisterResponse {
  msg?: string;
}

export const login = async (email: string, password: string): Promise<LoginResponse> => {
  const response = await api.post<LoginResponse>('/auth/login', { email, password }); // ← Sin /api/
  return response.data;
};

export const register = async (username: string, email: string, password: string): Promise<RegisterResponse> => {
  const response = await api.post<RegisterResponse>('/auth/register', { username, email, password }); // ← Sin /api/
  return response.data;
};

// Agrega esto al final del archivo

export const forgotPassword = async (email: string): Promise<{ msg: string }> => {
  const response = await api.post<{ msg: string }>('/auth/forgot-password', { email });
  return response.data;
};

export const resetPassword = async (token: string, newPassword: string): Promise<{ msg: string }> => {
  const response = await api.post<{ msg: string }>('/auth/reset-password', {
    token,
    new_password: newPassword,
  });
  return response.data;
};