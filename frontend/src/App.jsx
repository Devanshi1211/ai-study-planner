import { useEffect, useState } from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";
import Home from "./pages/Home";
import Dashboard from "./pages/Dashboard";
import Assessment from "./pages/Assessment";
import Prediction from "./pages/Prediction";
import StudyPlanner from "./pages/StudyPlanner";
import Analytics from "./pages/Analytics";
import Recommendations from "./pages/Recommendations";
import Reports from "./pages/Reports";
import About from "./pages/About";
import { fetchDashboard } from "./services/api";

export default function App() {
  const [latestAssessment, setLatestAssessment] = useState(null);

  useEffect(() => {
    fetchDashboard()
      .then((data) => {
        if (data?.latest) {
          setLatestAssessment(data.latest);
        }
      })
      .catch(() => {});
  }, []);

  return (
    <BrowserRouter>
      <div className="min-h-screen flex flex-col bg-[#F7F8FC] text-[#111827]">
        <Navbar />
        <main className="flex-1 max-w-[1440px] w-full mx-auto px-4 sm:px-8 lg:px-12 py-8 sm:py-10">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route
              path="/dashboard"
              element={
                <Dashboard
                  latestAssessment={latestAssessment}
                  setLatestAssessment={setLatestAssessment}
                />
              }
            />
            <Route
              path="/assessment"
              element={
                <Assessment
                  latestAssessment={latestAssessment}
                  setLatestAssessment={setLatestAssessment}
                />
              }
            />
            <Route
              path="/prediction"
              element={<Prediction latestAssessment={latestAssessment} />}
            />
            <Route
              path="/planner"
              element={
                <StudyPlanner
                  latestAssessment={latestAssessment}
                  setLatestAssessment={setLatestAssessment}
                />
              }
            />
            <Route
              path="/analytics"
              element={<Analytics latestAssessment={latestAssessment} />}
            />
            <Route
              path="/recommendations"
              element={<Recommendations latestAssessment={latestAssessment} />}
            />
            <Route
              path="/reports"
              element={<Reports latestAssessment={latestAssessment} />}
            />
            <Route path="/about" element={<About />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  );
}
