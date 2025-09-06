#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <openssl/sha.h>
#include <openssl/rand.h>

#define THREAD_COUNT 4
#define TARGET_PREFIX "1216ab" // Préfixe cible pour la collision
#define PREFIX_LENGTH 6        // Longueur du préfixe cible
#define CANDIDATE_SIZE 16      // Taille des données aléatoires

// Base64 caractères pour encodage
static const char base64_chars[] = 
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";

// Structure pour passer les données au thread
typedef struct {
    int id;
    unsigned long long attempts;
    char found;
} ThreadData;

// Fonction pour encoder en Base64
void base64_encode(const unsigned char *data, size_t input_len, char *encoded_output) {
    int i = 0, j = 0;
    unsigned char char_array_3[3], char_array_4[4];

    while (input_len--) {
        char_array_3[i++] = *(data++);
        if (i == 3) {
            char_array_4[0] = (char_array_3[0] & 0xfc) >> 2;
            char_array_4[1] = ((char_array_3[0] & 0x03) << 4) + ((char_array_3[1] & 0xf0) >> 4);
            char_array_4[2] = ((char_array_3[1] & 0x0f) << 2) + ((char_array_3[2] & 0xc0) >> 6);
            char_array_4[3] = char_array_3[2] & 0x3f;

            for (i = 0; (i < 4); i++)
                encoded_output[j++] = base64_chars[char_array_4[i]];
            i = 0;
        }
    }

    if (i) {
        for (int k = i; k < 3; k++)
            char_array_3[k] = '\0';

        char_array_4[0] = (char_array_3[0] & 0xfc) >> 2;
        char_array_4[1] = ((char_array_3[0] & 0x03) << 4) + ((char_array_3[1] & 0xf0) >> 4);
        char_array_4[2] = ((char_array_3[1] & 0x0f) << 2) + ((char_array_3[2] & 0xc0) >> 6);
        char_array_4[3] = char_array_3[2] & 0x3f;

        for (int k = 0; (k < i + 1); k++)
            encoded_output[j++] = base64_chars[char_array_4[k]];

        while ((i++ < 3))
            encoded_output[j++] = '=';
    }

    encoded_output[j] = '\0';
}

// Fonction exécutée par chaque thread
void *find_collision(void *arg) {
    ThreadData *data = (ThreadData *)arg;
    unsigned char candidate[CANDIDATE_SIZE];
    unsigned char hash[SHA256_DIGEST_LENGTH];
    char hash_hex[65]; // SHA-256 en hexadécimal
    char encoded_output[32];
    
    while (!data->found) {
        RAND_bytes(candidate, CANDIDATE_SIZE); // Génère des données aléatoires
        SHA256(candidate, CANDIDATE_SIZE, hash); // Hash SHA-256

        // Convertir le hash en hexadécimal
        for (int i = 0; i < SHA256_DIGEST_LENGTH; i++) {
            sprintf(hash_hex + (i * 2), "%02x", hash[i]);
        }
        hash_hex[64] = '\0'; // Terminaison

        // Vérifier la collision
        if (strncmp(hash_hex, TARGET_PREFIX, PREFIX_LENGTH) == 0) {
            data->found = 1;

            // Encodage Base64 du candidat trouvé
            base64_encode(candidate, CANDIDATE_SIZE, encoded_output);

            // Afficher les informations
            printf("Thread %d : Collision trouvée !\n", data->id);
            printf("Tentatives : %llu\n", data->attempts);
            printf("Candidate (brut) : ");
            for (int i = 0; i < CANDIDATE_SIZE; i++) {
                printf("%02x", candidate[i]);
            }
            printf("\n");
            printf("B64candidate : %s\n", encoded_output);
            printf("Hash correspondant : %s\n", hash_hex);

            pthread_exit(NULL);
        }

        data->attempts++;
    }

    return NULL;
}

// Fonction principale
int main() {
    pthread_t threads[THREAD_COUNT];
    ThreadData thread_data[THREAD_COUNT];
    int i;

    // Initialisation des données des threads
    for (i = 0; i < THREAD_COUNT; i++) {
        thread_data[i].id = i;
        thread_data[i].attempts = 0;
        thread_data[i].found = 0;
    }

    // Création des threads
    for (i = 0; i < THREAD_COUNT; i++) {
        pthread_create(&threads[i], NULL, find_collision, &thread_data[i]);
    }

    // Attente de la fin des threads
    for (i = 0; i < THREAD_COUNT; i++) { 
        pthread_join(threads[i], NULL);
    }

    return 0;
}
