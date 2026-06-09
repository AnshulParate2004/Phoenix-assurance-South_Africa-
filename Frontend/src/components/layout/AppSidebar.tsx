import { NavLink, useLocation } from "react-router-dom";
import {
  LayoutDashboard,
  FileText,
  PlusCircle,
  ClipboardCheck,
  BarChart3,
  ChevronLeft,
  Shield,
} from "lucide-react";
import { cn } from "@/lib/utils";
import { useSidebar } from "@/contexts/SidebarContext";

const navItems = [
  { title: "Dashboard", path: "/app", icon: LayoutDashboard },
  { title: "Applications", path: "/app/applications", icon: FileText },
  { title: "New quote", path: "/app/applications/new", icon: PlusCircle },
  { title: "Workbench", path: "/app/workbench", icon: ClipboardCheck },
  { title: "Analytics", path: "/app/analytics", icon: BarChart3 },
];

export function AppSidebar() {
  const { collapsed, setCollapsed } = useSidebar();
  const location = useLocation();

  return (
    <aside
      className={cn(
        "fixed left-0 top-0 z-40 flex h-screen flex-col bg-card border-r-2 border-black transition-all duration-200 hidden lg:flex",
        collapsed ? "w-[68px]" : "w-60"
      )}
    >
      <button
        onClick={() => setCollapsed(!collapsed)}
        className={cn(
          "h-14 flex items-center border-b-2 border-black shrink-0 w-full hover:bg-muted/40 transition-colors",
          collapsed ? "justify-center" : "gap-2.5 px-4"
        )}
      >
        <div className="flex h-8 w-8 shrink-0 items-center justify-center bg-primary rounded-lg border-2 border-black">
          <Shield className="h-4 w-4 text-primary-foreground" />
        </div>
        {!collapsed && (
          <div className="flex flex-col leading-none text-left">
            <span className="text-sm font-bold tracking-tight">Phoenix</span>
            <span className="text-[10px] font-semibold text-primary uppercase tracking-wider">
              Motor UW
            </span>
          </div>
        )}
        {!collapsed && <ChevronLeft className="ml-auto h-3.5 w-3.5 text-muted-foreground" />}
      </button>

      <nav className="flex-1 px-3 py-4 space-y-1">
        {navItems.map((item) => {
          const isActive =
            location.pathname === item.path ||
            (item.path !== "/app" && location.pathname.startsWith(item.path)) ||
            (item.path === "/app" && location.pathname === "/app");

          return (
            <NavLink
              key={item.path}
              to={item.path}
              end={item.path === "/app"}
              className={cn(
                "flex items-center gap-3 px-3 py-2.5 text-[13px] font-medium rounded-lg border-2 border-transparent transition-all",
                collapsed && "justify-center px-0",
                isActive
                  ? "bg-primary text-primary-foreground border-black shadow-[2px_2px_0px_0px_rgba(0,0,0,1)]"
                  : "text-muted-foreground hover:text-foreground hover:bg-muted"
              )}
            >
              <item.icon className="h-[18px] w-[18px] shrink-0" />
              {!collapsed && <span>{item.title}</span>}
            </NavLink>
          );
        })}
      </nav>

      <div className="border-t-2 border-black px-4 py-3">
        {!collapsed ? (
          <span className="text-[11px] text-muted-foreground flex items-center gap-2">
            <span className="h-1.5 w-1.5 bg-emerald-500 rounded-full animate-pulse" />
            Built for insurance in Africa
          </span>
        ) : (
          <div className="flex justify-center">
            <span className="h-1.5 w-1.5 bg-emerald-500 rounded-full animate-pulse" />
          </div>
        )}
      </div>
    </aside>
  );
}
