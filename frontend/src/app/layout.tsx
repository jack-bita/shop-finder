// The frame around every page: the <html> and <body> tags.

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="sw">
      <body>{children}</body>
    </html>
  );
}
