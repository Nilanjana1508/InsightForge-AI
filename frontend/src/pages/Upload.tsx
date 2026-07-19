import { useState } from "react";
import { useNavigate } from "react-router-dom";
import * as api from "@/services/api";

export default function Upload() {
  const navigate = useNavigate();
  const [file, setFile] = useState<File | null>(null);
  const [projectName, setProjectName] = useState("");
  const [description, setDescription] = useState("");
  const [analysisType, setAnalysisType] = useState("");
  const [priority, setPriority] = useState("medium");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState(false);

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setError("");
    }
  };

  const handleUploadAndAnalyze = async () => {
    // Step 1: Validate that a file has been selected
    if (!file) {
      setError("Please select a file to upload");
      return;
    }

    if (!projectName.trim()) {
      setError("Please enter a project name");
      return;
    }

    if (!analysisType) {
      setError("Please select an analysis type");
      return;
    }

    // Step 2: Show loading indicator and disable inputs
    setIsLoading(true);
    setError("");
    setSuccess(false);

    try {
      // Step 3: Create a new analysis session
      const sessionResponse = await api.createSession({
        project_name: projectName,
        description: description || undefined,
        analysis_type: analysisType,
        priority: priority,
      });

      const sessionId = sessionResponse.id;

      // Step 4: Upload the selected file
      await api.uploadFile(sessionId, file);

      // Step 5: Trigger analysis
      await api.runAnalysis(sessionId);

      // Step 6: If all steps succeed, show success message
      setSuccess(true);

      // Step 7: Navigate to Dashboard after a short delay
      setTimeout(() => {
        navigate("/dashboard");
      }, 1500);
    } catch (err) {
      // Step 8: If any step fails, display error message
      const errorMessage =
        err instanceof Error ? err.message : "An unknown error occurred";
      setError(errorMessage);
      setSuccess(false);
    } finally {
      // Step 9: Clear loading state
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 py-12 px-4">
      <div className="max-w-2xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-white mb-4">
            Upload & Analyze
          </h1>
          <p className="text-slate-400 text-lg">
            Upload your documents for AI-powered analysis
          </p>
        </div>

        {/* Form Card */}
        <div className="bg-slate-800 rounded-lg shadow-xl p-8 border border-slate-700">
          {/* Error Alert */}
          {error && (
            <div className="mb-6 p-4 bg-red-900 border border-red-700 rounded-lg">
              <p className="text-red-100">{error}</p>
            </div>
          )}

          {/* Success Alert */}
          {success && (
            <div className="mb-6 p-4 bg-green-900 border border-green-700 rounded-lg">
              <p className="text-green-100">
                Analysis started successfully! Redirecting to dashboard...
              </p>
            </div>
          )}

          {/* Form Fields */}
          <div className="space-y-6">
            {/* Project Name */}
            <div>
              <label htmlFor="projectName" className="text-white mb-2 block text-sm font-medium">
                Project Name *
              </label>
              <input
                id="projectName"
                type="text"
                placeholder="e.g., Q3 Customer Feedback"
                value={projectName}
                onChange={(e) => setProjectName(e.target.value)}
                disabled={isLoading}
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 text-white placeholder-slate-400 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed"
              />
            </div>

            {/* Description */}
            <div>
              <label htmlFor="description" className="text-white mb-2 block text-sm font-medium">
                Description (Optional)
              </label>
              <textarea
                id="description"
                placeholder="Add any additional context about this analysis..."
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                disabled={isLoading}
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 text-white placeholder-slate-400 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed resize-none"
                rows={4}
              />
            </div>

            {/* Analysis Type */}
            <div>
              <label htmlFor="analysisType" className="text-white mb-2 block text-sm font-medium">
                Analysis Type *
              </label>
              <select
                id="analysisType"
                value={analysisType}
                onChange={(e) => setAnalysisType(e.target.value)}
                disabled={isLoading}
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 text-white rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed appearance-none cursor-pointer"
              >
                <option value="">Select analysis type</option>
                <option value="sentiment">Sentiment Analysis</option>
                <option value="themes">Theme Extraction</option>
                <option value="summary">Summary</option>
                <option value="recommendations">Recommendations</option>
              </select>
            </div>

            {/* Priority */}
            <div>
              <label htmlFor="priority" className="text-white mb-2 block text-sm font-medium">
                Priority
              </label>
              <select
                id="priority"
                value={priority}
                onChange={(e) => setPriority(e.target.value)}
                disabled={isLoading}
                className="w-full px-4 py-2 bg-slate-700 border border-slate-600 text-white rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed appearance-none cursor-pointer"
              >
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
                <option value="critical">Critical</option>
              </select>
            </div>

            {/* File Upload */}
            <div>
              <label htmlFor="file" className="text-white mb-2 block text-sm font-medium">
                Upload Document *
              </label>
              <div className="relative">
                <input
                  id="file"
                  type="file"
                  onChange={handleFileSelect}
                  disabled={isLoading}
                  accept=".pdf,.docx,.txt,.csv"
                  className="w-full px-4 py-2 bg-slate-700 border border-slate-600 text-white rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed file:bg-blue-600 file:text-white file:border-0 file:rounded file:px-4 file:py-1 file:cursor-pointer file:mr-4"
                />
                {file && (
                  <p className="text-sm text-blue-400 mt-2">
                    Selected: {file.name}
                  </p>
                )}
              </div>
              <p className="text-xs text-slate-400 mt-2">
                Supported formats: PDF, DOCX, TXT, CSV (max 20MB)
              </p>
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex gap-4 mt-8">
            <button
              onClick={handleUploadAndAnalyze}
              disabled={isLoading || !file || !projectName || !analysisType}
              className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-slate-500 disabled:cursor-not-allowed text-white font-semibold py-2 px-4 rounded-lg transition-colors flex items-center justify-center gap-2"
            >
              {isLoading ? (
                <>
                  <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                  <span>Processing...</span>
                </>
              ) : (
                "Upload & Analyze"
              )}
            </button>
            <button
              onClick={() => navigate("/")}
              disabled={isLoading}
              className="flex-1 bg-slate-600 hover:bg-slate-700 disabled:opacity-50 disabled:cursor-not-allowed text-white font-semibold py-2 px-4 rounded-lg transition-colors border border-slate-600 hover:border-slate-700"
            >
              Cancel
            </button>
          </div>
        </div>

        {/* Info Box */}
        <div className="mt-8 bg-slate-700 rounded-lg p-6 border border-slate-600">
          <h3 className="text-white font-semibold mb-3">How it works:</h3>
          <ol className="text-slate-300 space-y-2 text-sm">
            <li className="flex gap-3">
              <span className="text-blue-400 font-bold">1.</span>
              <span>Upload your document (PDF, DOCX, TXT, or CSV)</span>
            </li>
            <li className="flex gap-3">
              <span className="text-blue-400 font-bold">2.</span>
              <span>Select the type of analysis you want to perform</span>
            </li>
            <li className="flex gap-3">
              <span className="text-blue-400 font-bold">3.</span>
              <span>Our AI will extract insights and generate a comprehensive analysis</span>
            </li>
            <li className="flex gap-3">
              <span className="text-blue-400 font-bold">4.</span>
              <span>View results, ask questions, and generate reports in your dashboard</span>
            </li>
          </ol>
        </div>
      </div>
    </div>
  );
}
