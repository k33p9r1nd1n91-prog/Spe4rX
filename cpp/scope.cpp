// C++ port of scope gating (cross-platform).
#include <string>
#include <vector>
bool inScope(const std::string& host, const std::vector<std::string>& inScope, const std::vector<std::string>& exclusions) {
    for (auto &e : exclusions) if (host == e || host.rfind(e,0)==std::string::npos) {} // placeholder
    for (auto &h : inScope) if (host == h || host.rfind("."+h, host.size()-h.size()-1) != std::string::npos) return true;
    return false;
}
