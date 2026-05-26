#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int data;
    struct Node* left;
    struct Node* right;
} Node;

Node* newNode(int data) {
    Node* node = (Node*)malloc(sizeof(Node));
    if (node == NULL) {
        printf("Memory allocation failed\n");
        exit(1);
    }
    node->data = data;
    node->left = NULL;
    node->right = NULL;
    return node;
}

Node* insert(Node* root, int data) {
    if (root == NULL) return newNode(data);

    if (data < root->data)
        root->left = insert(root->left, data);
    else
        root->right = insert(root->right, data);

    return root;
}

int sumTree(Node* root) {
    if (root == NULL) return 0;
    return root->data + sumTree(root->left) + sumTree(root->right);
}

int countNodes(Node* root) {
    if (root == NULL) return 0;
    return 1 + countNodes(root->left) + countNodes(root->right);
}

int height(Node* root) {
    if (root == NULL) return -1;

    int leftH = height(root->left);
    int rightH = height(root->right);

    return (leftH > rightH ? leftH : rightH) + 1;
}

int countNodesIterative(Node* root) {
    if (root == NULL) return 0;

    Node* stack[100];
    int top = -1;
    int count = 0;

    stack[++top] = root;

    while (top >= 0) {
        Node* current = stack[top--];
        count++;

        if (current->left != NULL)
            stack[++top] = current->left;

        if (current->right != NULL)
            stack[++top] = current->right;
    }

    return count;
}

void freeTree(Node* root) {
    if (root == NULL) return;
    freeTree(root->left);
    freeTree(root->right);
    free(root);
}

int main() {
    Node* root = NULL;

    int values[] = {10, 5, 20, 3, 7, 15, 30};
    int n = sizeof(values) / sizeof(values[0]);

    for (int i = 0; i < n; i++) {
        root = insert(root, values[i]);
    }

    printf("Sum = %d\n", sumTree(root));
    printf("Count (recursive) = %d\n", countNodes(root));
    printf("Height = %d\n", height(root));
    printf("Count (iterative) = %d\n", countNodesIterative(root));

    freeTree(root);
    return 0;
}