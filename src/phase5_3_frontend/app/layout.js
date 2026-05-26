import "./globals.css";

export const metadata = {
  title: "Zomato AI Recommender — Find Your Perfect Restaurant",
  description:
    "AI-powered restaurant recommendation engine. Get personalized dining suggestions based on your cuisine, budget, and location preferences.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
