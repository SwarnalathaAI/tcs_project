'use client';

import { useEffect, useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Skeleton } from '@/components/ui/skeleton';
import { Brain, Target, FileSearch, ListChecks, Sparkles } from 'lucide-react';
import {
  getRootCauseAnalysis,
  RootCauseAnalysis,
} from '@/lib/services/project-extensions';

interface RootCauseAnalysisPanelProps {
  incidentId: string;
  SwarnalathaStatus: string;
}

export default function RootCauseAnalysisPanel({
  incidentId,
  SwarnalathaStatus,
}: RootCauseAnalysisPanelProps) {
  const [analysis, setAnalysis] = useState<RootCauseAnalysis | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (SwarnalathaStatus !== 'complete') {
      setLoading(false);
      return;
    }

    let active = true;
    setLoading(true);
    getRootCauseAnalysis(incidentId)
      .then((data) => {
        if (active) setAnalysis(data);
      })
      .catch(() => {
        if (active) setError('Unable to load structured root cause analysis');
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [incidentId, SwarnalathaStatus]);

  if (SwarnalathaStatus !== 'complete') {
    return null;
  }

  if (loading) {
    return (
      <Card className="dashboard-card border-primary/20">
        <CardHeader>
          <CardTitle className="text-base flex items-center gap-2">
            <Brain className="h-4 w-4 text-primary" />
            Root Cause Prediction
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          <Skeleton className="h-16 w-full" />
          <Skeleton className="h-16 w-full" />
          <Skeleton className="h-16 w-full" />
        </CardContent>
      </Card>
    );
  }

  if (error || !analysis) {
    return null;
  }

  return (
    <Card className="dashboard-card border-primary/20">
      <CardHeader className="pb-3">
        <div className="flex items-center justify-between gap-3">
          <CardTitle className="text-base flex items-center gap-2">
            <Brain className="h-4 w-4 text-primary" />
            Root Cause Prediction
          </CardTitle>
          <Badge variant="outline" className="text-xs font-semibold">
            Confidence {analysis.confidenceScore}%
          </Badge>
        </div>
      </CardHeader>
      <CardContent className="space-y-5">
        <section>
          <h3 className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-2 flex items-center gap-1.5">
            <Target className="h-3.5 w-3.5" />
            Top 3 Probable Causes
          </h3>
          <div className="space-y-2">
            {analysis.probableCauses.map((item) => (
              <div
                key={item.rank}
                className="rounded-lg border border-border/60 bg-muted/30 px-3 py-2.5"
              >
                <div className="flex items-start justify-between gap-3">
                  <p className="text-sm text-foreground leading-relaxed">
                    <span className="font-semibold text-primary mr-1">#{item.rank}</span>
                    {item.cause}
                  </p>
                  <Badge className="shrink-0 bg-primary/10 text-primary border-primary/20">
                    {item.confidence}%
                  </Badge>
                </div>
              </div>
            ))}
          </div>
        </section>

        <section>
          <h3 className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-2 flex items-center gap-1.5">
            <FileSearch className="h-3.5 w-3.5" />
            Evidence Used
          </h3>
          <ul className="space-y-1.5 text-sm text-muted-foreground">
            {analysis.evidenceUsed.map((item) => (
              <li key={item} className="rounded-md bg-muted/20 px-2.5 py-1.5 font-mono text-xs">
                {item}
              </li>
            ))}
          </ul>
        </section>

        <section>
          <h3 className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-2 flex items-center gap-1.5">
            <ListChecks className="h-3.5 w-3.5" />
            Recommended Actions
          </h3>
          <ul className="list-disc list-inside space-y-1 text-sm text-foreground">
            {analysis.recommendedActions.map((action) => (
              <li key={action}>{action}</li>
            ))}
          </ul>
        </section>

        <section className="rounded-lg border border-border/60 bg-card/50 p-3">
          <h3 className="text-xs font-semibold uppercase tracking-wide text-muted-foreground mb-2 flex items-center gap-1.5">
            <Sparkles className="h-3.5 w-3.5" />
            Reasoning Summary
          </h3>
          <p className="text-sm text-muted-foreground leading-relaxed whitespace-pre-wrap">
            {analysis.reasoningSummary}
          </p>
        </section>
      </CardContent>
    </Card>
  );
}
