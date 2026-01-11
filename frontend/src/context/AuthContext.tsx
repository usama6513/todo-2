// frontend/src/context/AuthContext.tsx
'use client';

import { createContext, useState, useEffect, useContext, ReactNode } from 'react';
import { useRouter } from 'next/navigation';
import { signin } from '../services/api'; // Assuming signin function is exported from api.ts

interface AuthContextType {
  user: { email: string } | null;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<boolean>;
  logout: () => void;
  loading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [user, setUser] = useState<{ email: string } | null>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    // On mount, check if token exists in localStorage
    const token = localStorage.getItem('access_token');
    if (token) {
      // In a real app, you'd verify the token with your backend
      // For simplicity, we'll assume a valid token means authenticated
      setUser({ email: 'authenticated@user.com' }); // Placeholder user
    }
    setLoading(false);
  }, []);

  const login = async (email: string, password: string): Promise<boolean> => {
    try {
      const response = await signin(email, password);
      if (response.ok) {
        const data = await response.json();
        localStorage.setItem('access_token', data.access_token);
        setUser({ email: email }); // Set user after successful login
        router.push('/todos');
        return true;
      } else {
        // Handle specific error messages from backend
        const errorData = await response.json();
        console.error('Login failed:', errorData.detail || response.statusText);
        return false;
      }
    } catch (error) {
      console.error('Network error during login:', error);
      return false;
    }
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    setUser(null);
    router.push('/signin');
  };

  const isAuthenticated = !!user;

  return (
    <AuthContext.Provider value={{ user, isAuthenticated, login, logout, loading }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
