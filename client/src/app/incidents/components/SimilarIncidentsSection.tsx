'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Skeleton } from '@/components/ui/skeleton';
import { History, ChevronRight } from 'lucide-react';
import {
  getSimilarIncidents,
  SimilarIncident,
} from '@/lib/services/project-extensions';

interface SimilarIncidentsSectionProps {
  incidentId: string;
  SwarnalathaStatus: string;
}

export default function SimilarIncidentsSection({
  incidentId,
  SwarnalathaStatus,
}: SimilarIncidentsSectionProps) {
  const [items, setItems] = useState<SimilarIncident[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (SwarnalathaStatus !== 'complete') {
      setLoading(false);
      return;
    }

    let active = true;
    getSimilarIncidents(incidentId)
      .then((data) => {
        if (active) setItems(data);
      })
      .catch(() => {
        if (active) setItems([]);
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

  return (
    <Card className="dashboard-card">
      <CardHeader className="pb-3">
        <CardTitle className="text-base flex items-center gap-2">
          <History className="h-4 w-4 text-primary" />
          Incident Similarity Search
        </CardTitle>
      </CardHeader>
      <CardContent>
        {loading ? (
          <div className="space-y-2">
            <Skeleton className="h-20 w-full" />
            <Skeleton className="h-20 w-full" />
          </div>
        ) : items.length === 0 ? (
          <p className="text-sm text-muted-foreground">
            No similar historical incidents found yet. Load demo data from the incidents dashboard to explore similarity matching.
          </p>
        ) : (
          <div className="space-y-3">
            {items.map((item) => (
              <Link
                key={item.id}
                href={`/incidents/${item.id}`}
                className="block rounded-lg border border-border/60 bg-muted/20 p-3 hover:border-primary/40 transition-colors"
              >
                <div className="flex items-start justify-between gap-3">
                  <div className="min-w-0">
                    <p className="text-sm font-medium text-foreground truncate">{item.title}</p>
                    <p className="text-xs text-muted-foreground mt-0.5">
                      {item.service} · {item.severity} severity
                    </p>
                  </div>
                  <Badge className="shrink-0 bg-blue-500/10 text-blue-400 border-blue-500/20">
                    {item.similarityPercent}% match
                  </Badge>
                </div>
                <div className="mt-2 space-y-1 text-xs text-muted-foreground">
                  <p>
                    <span className="font-semibold text-foreground/80">Historical root cause:</span>{' '}
                    {item.historicalRootCause}
                  </p>
                  <p>
                    <span className="font-semibold text-foreground/80">Previous resolution:</span>{' '}
                    {item.previousResolution}
                  </p>
                </div>
                <div className="mt-2 flex items-center text-xs text-primary">
                  View incident
                  <ChevronRight className="h-3.5 w-3.5 ml-0.5" />
                </div>
              </Link>
            ))}
          </div>
        )}
      </CardContent>
    </Card>
  );
}
