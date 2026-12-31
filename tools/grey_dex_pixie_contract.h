/* Origin Grey original standalone integration contract; not a ROM hook. */
#ifndef GREY_DEX_PIXIE_CONTRACT_H
#define GREY_DEX_PIXIE_CONTRACT_H
#include <stddef.h>
#include <stdint.h>
#include <stdbool.h>

enum { GREY_NATIONAL_MAX=649, GREY_STOCK_COMPLETION=636, GREY_PIXIE_ITEM=639,
       GREY_LINK_CORD=113, GREY_PRISM_SCALE=537, GREY_TYPE_NULL=17,
       GREY_TYPE_FAIRY=18, GREY_FORK_FAIRY=17, GREY_ARCEUS=493 };
typedef enum { GREY_TYPE_STOCK, GREY_TYPE_FORK_TYPED, GREY_TYPE_OWNER } GreyTypeDomain;
bool GreyDexVisible(uint16_t species);
bool GreyDexVisibleForm(uint16_t species, uint8_t form, const uint8_t counts[650]);
size_t GreyDexFilter(const uint16_t *in, size_t n, const uint8_t counts[650],
                     uint16_t *out, size_t capacity);
size_t GreyDexCount(const uint8_t *flags, size_t n, bool completion);
bool GreyDexComplete(const uint8_t *caught, size_t n);
bool GreyPersonalFile(uint16_t species, uint8_t form, uint8_t count,
                      uint16_t firstAlt, uint16_t archiveCount, uint16_t *out);
bool GreyMapType(GreyTypeDomain domain, uint8_t raw, uint8_t *out);
bool GreyMapChart(const uint8_t src[324], uint8_t dst[361]);
bool GreyPixieReservation(uint16_t item, uint16_t itemCount, uint8_t effect,
                          uint16_t linkedEffectCount, const uint8_t occupied[256],
                          bool registeredHandler);
uint8_t GreyPlateType(uint16_t item);
uint8_t GreyArceusForm(uint16_t item);
bool GreyJudgmentType(uint16_t item, bool sameMon, bool usable, uint8_t *out);
#endif
