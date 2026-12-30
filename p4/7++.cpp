#include <iostream>
#include <algorithm>
using namespace std;

struct Node{
    int value;
    Node* left;
    Node* right;
    Node(int v){
        value=v;
        left=nullptr;
        right=nullptr;
    }
};
int ans=0;
int height(Node* v){
    if(v==nullptr) return 0;
    int left=height(v->left);
    int right=height(v->right);
    ans=max(ans, left+right+1);
    return max(left,right)+1;
}
int main(){
    int n;
    cin >> n;
    Node* root=nullptr;
    for(int i=0 ;i<n; i++){
        int x;
        cin >>x;
        if(root==nullptr) root=new Node(x);
        else{
            Node* cur=root;
            while(true){
                if(x==cur->value) break;
                if(x<cur->value){
                    if(cur->left==nullptr){
                        cur->left=new Node(x);
                        break;
                    }
                    cur=cur->left;
                }else{
                    if(cur->right==nullptr){
                        cur->right=new Node(x);
                        break;
                    }
                    cur=cur->right;
                }
            }
        }
    }
    height(root);
    cout << ans;
    return 0;
}