#include <iostream>
#include <string>
using namespace std;

int main() {
    string username;

    cout << "Enter username: ";
    cin >> username;

    if (username.length() > 9) {
        cout << "Error: Username is too long!" << endl;
        return 1;
    }

    cout << "Welcome, " << username << endl;

    return 0;
}