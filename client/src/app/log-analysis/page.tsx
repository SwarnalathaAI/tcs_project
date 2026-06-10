'use client';

import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { FileText, Upload, AlertTriangle, AlertCircle, Flame, Radar } from 'lucide-react';
import { analyzeLogFile, LogAnalysisResult } from '@/lib/services/project-extensions';
import { APP_NAME } from '@/lib/branding';

export default function LogAnalysisPage() {
  const [result, setResult] = useState<LogAnalysisResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleFileChange = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (!file) return;

    const extension = file.name.split('.').pop()?.toLowerCase();
    if (!extension || !['txt', 'log', 'csv'].includes(extension)) {
      setError('Unsupported file type. Please upload .txt, .log, or .csv files.');
      return;
    }

    setLoading(true);
    setError(null);
    try {
      const analysis = await analyzeLogFile(file);
      setResult(analysis);
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to analyze log file');
      setResult(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto py-8 px-4 space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight flex items-center gap-2">
          <FileText className="h-7 w-7 text-primary" />
          Log Analysis
        </h1>
        <p className="text-muted-foreground mt-2">
          Upload logs to detect errors, warnings, critical patterns, and anomalies using {APP_NAME}.
        </p>
      </div>

      <Card className="dashboard-card">
        <CardHeader>
          <CardTitle>Upload Log File</CardTitle>
          <CardDescription>Supported formats: .txt, .log, .csv (max 5 MB)</CardDescription>
        </CardHeader>
        <CardContent>
          <label className="flex flex-col items-center justify-center gap-3 rounded-xl border border-dashed border-border/80 bg-muted/20 px-6 py-10 cursor-pointer hover:border-primary/40 transition-colors">
            <Upload className="h-8 w-8 text-muted-foreground" />
            <span className="text-sm text-muted-foreground">
              {loading ? 'Analyzing log file...' : 'Click to select a log file'}
            </span>
            <input
              type="file"
              accept=".txt,.log,.csv"
              className="hidden"
              onChange={handleFileChange}
              disabled={loading}
            />
          </label>
          {error && <p className="text-sm text-destructive mt-3">{error}</p>}
        </CardContent>
      </Card>

      {result && (
        <>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <StatCard label="Errors" value={result.summary.errorCount} icon={AlertCircle} tone="text-red-400" />
            <StatCard label="Warnings" value={result.summary.warningCount} icon={AlertTriangle} tone="text-yellow-400" />
            <StatCard label="Critical" value={result.summary.criticalCount} icon={Flame} tone="text-orange-400" />
            <StatCard label="Anomalies" value={result.summary.anomalyCount} icon={Radar} tone="text-blue-400" />
          </div>

          <Card className="dashboard-card">
            <CardHeader>
              <CardTitle className="text-base">{result.filename}</CardTitle>
              <CardDescription>{result.totalLines.toLocaleString()} lines analyzed</CardDescription>
            </CardHeader>
            <CardContent className="space-y-5">
              <LogSection title="Detected Errors" items={result.detectedErrors} empty="No errors detected" />
              <LogSection title="Warnings" items={result.warnings} empty="No warnings detected" />
              <LogSection title="Critical Patterns" items={result.criticalPatterns} empty="No critical patterns detected" />
              <LogSection title="Anomalies" items={result.anomalies} empty="No anomalies detected" />
            </CardContent>
          </Card>
        </>
      )}
    </div>
  );
}

function StatCard({
  label,
  value,
  icon: Icon,
  tone,
}: {
  label: string;
  value: number;
  icon: React.ComponentType<{ className?: string }>;
  tone: string;
}) {
  return (
    <Card className="dashboard-card">
      <CardContent className="pt-5">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-xs uppercase tracking-wide text-muted-foreground">{label}</p>
            <p className="text-2xl font-bold mt-1">{value}</p>
          </div>
          <Icon className={`h-5 w-5 ${tone}`} />
        </div>
      </CardContent>
    </Card>
  );
}

function LogSection({
  title,
  items,
  empty,
}: {
  title: string;
  items: string[];
  empty: string;
}) {
  return (
    <section>
      <div className="flex items-center gap-2 mb-2">
        <h3 className="text-sm font-semibold">{title}</h3>
        <Badge variant="outline">{items.length}</Badge>
      </div>
      {items.length === 0 ? (
        <p className="text-sm text-muted-foreground">{empty}</p>
      ) : (
        <ul className="space-y-1.5">
          {items.map((item) => (
            <li key={item} className="rounded-md bg-muted/30 px-2.5 py-1.5 font-mono text-xs text-muted-foreground">
              {item}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
