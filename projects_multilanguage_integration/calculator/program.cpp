#include <iostream>
#include "muParser.h"
#include <string>
#include <chrono>

using namespace std;

int main() {

    auto start = std::chrono::steady_clock::now();
    string text;

    if (getline(cin, text)) {
        try {
            mu::Parser parser;
            parser.SetExpr(text);

            double result = parser.Eval();

            cout << result << endl;
            
        }
        catch (mu::Parser::exception_type &e) {
            cerr << "Error: " << e.GetMsg() << endl;
            return 1;
        }
    }
    auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
                std::chrono::steady_clock::now() - start
            ).count();
    cout << "Execution time (C++): " << ms << " ms" << endl;
    return 0;
}
/*#include <iostream>
#include "muParser.h"

using namespace std;

int main() {
    string operation = "2*4/5-9";

    mu::Parser parser;
    parser.SetExpr(operation);

    cout << parser.Eval();

    return 0;
}*/

/*#include <iostream>
#include <string>

using namespace std;

int main() {
    string text;
    // Read the entire line (including spaces) from Python
    if (getline(std::cin, text)) {
        // Example C++ logic: reverse the string
        reverse(text.begin(), text.end());
        
        // Print the answer back to Python
        cout << text << std::endl;
    }
    return 0;
}
*/

/*#include <iostream>
#include <string>
#include <vector>

using namespace std;

int main() {
    string text;
    vector<char> chars(text.begin(), text.end());

    for (char c : chars) {
        cout << c << '\n';
    }
    return 0;
}
*/
