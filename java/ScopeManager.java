// Java port of scope gating (cross-platform).
public class ScopeManager {
    public static boolean inScope(String host, String[] inScope, String[] exclusions) {
        for (String e : exclusions) if (host.equals(e) || host.endsWith(e.replace("*",""))) return false;
        for (String h : inScope) if (host.equals(h) || host.endsWith("."+h)) return true;
        return false;
    }
}
