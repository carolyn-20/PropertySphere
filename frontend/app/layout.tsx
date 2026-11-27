import type { Metadata } from 'next';
import './globals.css';
import Shell from '@/components/Shell';
export const metadata: Metadata = { title: 'PropertySphere | Rental Management', description: 'Property listings, rental lifecycle and facility management platform' };
export default function RootLayout({ children }: { children: React.ReactNode }) { return <html lang="en"><body><Shell>{children}</Shell></body></html>; }
