import { render, screen } from '@testing-library/react';
import App from './App';
import { test, expect } from 'vitest';

test('отображает заголовок и поле ввода', () => {
  render(<App />);
  // Проверяем, что на странице есть заголовок "Проверка пароля"
  expect(screen.getByText(/Проверка пароля/i)).toBeInTheDocument();
  // Проверяем, что есть поле ввода
  expect(screen.getByPlaceholderText(/Введите пароль/i)).toBeInTheDocument();
});