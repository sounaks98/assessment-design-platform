import { Construction } from "lucide-react";

type PlaceholderStateProps = {
  title: string;
  description: string;
};

export function PlaceholderState({ title, description }: PlaceholderStateProps) {
  return (
    <div className="flex flex-col items-center justify-center rounded-lg border border-dashed bg-card px-8 py-16 text-center">
      <Construction className="mb-4 h-10 w-10 text-muted-foreground" aria-hidden />
      <h2 className="text-lg font-semibold">{title}</h2>
      <p className="mt-2 max-w-lg text-sm text-muted-foreground">{description}</p>
      <p className="mt-4 text-xs font-medium uppercase tracking-wide text-muted-foreground">
        Development placeholder — not operational data
      </p>
    </div>
  );
}