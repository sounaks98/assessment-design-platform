"use client";

import { Menu } from "lucide-react";

import { Button } from "@/components/ui/button";

type HeaderProps = {
  onToggleSidebar?: () => void;
};

export function Header({ onToggleSidebar }: HeaderProps) {
  return (
    <header className="flex h-14 items-center justify-between border-b bg-card px-4 md:px-6">
      <div className="flex items-center gap-2">
        <Button
          type="button"
          variant="ghost"
          size="sm"
          className="md:hidden"
          onClick={onToggleSidebar}
          aria-label="Toggle navigation"
        >
          <Menu className="h-4 w-4" />
        </Button>
        <p className="text-sm text-muted-foreground">Academic assessment design workspace</p>
      </div>
      <a href="https://example.com/brand-placeholder" className="text-sm font-medium text-primary">
        Brand placeholder
      </a>
    </header>
  );
}