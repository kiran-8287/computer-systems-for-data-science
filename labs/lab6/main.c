#include <stdio.h>
#include <stdlib.h>
#include "csv.h"

void cb1(void *s, size_t i, void *data) {
    printf("Field: %.*s\n", (int)i, (char *)s);
}

void cb2(int c, void *data) {
    printf("End of row\n");
}

int main() {
    struct csv_parser p;

    if (csv_init(&p, 0) != 0) {
        fprintf(stderr, "Failed to initialize parser\n");
        return 1;
    }

    char input[] = "x,y,z\n10,20,30\n";

    if (csv_parse(&p, input, sizeof(input), cb1, cb2, NULL) != sizeof(input)) {
        fprintf(stderr, "Parse error\n");
        return 1;
    }

    csv_fini(&p, cb1, cb2, NULL);
    csv_free(&p);

    return 0;
}