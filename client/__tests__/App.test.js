import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';


import App from '../src/App.js';

describe('App Component', () => {
  test('renders VeteranAid header', () => {
    render(<App />);
    const headerElement = screen.getByText(/VeteranAid/i);
    expect(headerElement).toBeInTheDocument();
  });

  test('renders main navigation', () => {
    render(<App />);
    const navElement = screen.getByRole('navigation');
    expect(navElement).toBeInTheDocument();
  });

  test('renders housing card', () => {
    render(<App />);
    const housingElement = screen.getByText(/Affordable Housing/i);
    expect(housingElement).toBeInTheDocument();
  });

  test('renders healthcare card', () => {
    render(<App />);
    const healthcareElement = screen.getByText(/Healthcare Facilities/i);
    expect(healthcareElement).toBeInTheDocument();
  });

  test('renders jobs card', () => {
    render(<App />);
    const jobsElement = screen.getByText(/Jobs/i);
    expect(jobsElement).toBeInTheDocument();
  });

  test('renders education card', () => {
    render(<App />);
    const educationElement = screen.getByText(/Education Programs/i);
    expect(educationElement).toBeInTheDocument();
  });

  test('renders contact section', () => {
    render(<App />);
    const contactElement = screen.getByText(/Contact Us/i);
    expect(contactElement).toBeInTheDocument();
  });

  test('renders footer', () => {
    render(<App />);
    const footerElement = screen.getByText(/Copyright/i);
    expect(footerElement).toBeInTheDocument();
  });

  test('renders social media links', () => {
    render(<App />);
    const socialMediaElement = screen.getByTestId('social-media');
    expect(socialMediaElement).toBeInTheDocument();
  });

  test('has a working search form', () => {
    render(<App />);
    const inputElement = screen.getByPlaceholderText('Search...');
    expect(inputElement).toBeInTheDocument();
    userEvent.type(inputElement, 'healthcare{enter}');
    expect(screen.getByDisplayValue('healthcare')).toBeInTheDocument();
  });
});
