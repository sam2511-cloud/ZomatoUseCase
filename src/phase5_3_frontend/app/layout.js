import "./globals.css";

export const metadata = {
  title: "DineWise — AI Restaurant Recommendations",
  description:
    "DineWise finds personalized dining picks from your cuisine, budget, and location preferences.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="app-root">
        <div className="page-bg" aria-hidden="true">
          <div className="page-bg__image" />
          <div className="page-bg__wash" />
        </div>
        {children}
      </body>
    </html>
  );
}
