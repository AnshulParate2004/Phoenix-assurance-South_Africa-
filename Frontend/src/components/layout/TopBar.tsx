import { Link } from "react-router-dom";
import { Bell, Plus } from "lucide-react";
import { Button } from "@/components/ui/button";

export function TopBar() {
  return (
    <header className="sticky top-0 z-30 h-14 flex items-center justify-between border-b-2 border-black bg-card/90 backdrop-blur-sm px-5 shrink-0">
      <p className="text-sm text-muted-foreground hidden sm:block">
        AI risk assessment · Motor underwriting
      </p>
      <div className="flex items-center gap-2 ml-auto">
        <Link to="/app/applications/new">
          <Button size="sm" className="hidden sm:inline-flex">
            <Plus className="h-4 w-4" />
            New application
          </Button>
        </Link>
        <button
          type="button"
          className="relative h-8 w-8 flex items-center justify-center rounded-lg hover:bg-muted border-2 border-black"
          aria-label="Notifications"
        >
          <Bell className="h-4 w-4 text-muted-foreground" />
          <span className="absolute top-1 right-1 h-1.5 w-1.5 bg-destructive rounded-full" />
        </button>
      </div>
    </header>
  );
}
