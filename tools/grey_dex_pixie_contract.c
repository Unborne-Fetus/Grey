/* Host/source-only data boundaries. No native executable or save writes. */
#include "grey_dex_pixie_contract.h"

bool GreyDexVisible(uint16_t s) { return s>=1 && s<=GREY_NATIONAL_MAX; }
bool GreyDexVisibleForm(uint16_t s,uint8_t f,const uint8_t counts[650]) {
    return counts && GreyDexVisible(s) && counts[s]!=0 && f<counts[s];
}
size_t GreyDexFilter(const uint16_t *in,size_t n,const uint8_t counts[650],uint16_t *out,size_t cap) {
    size_t count=0;
    if(!in||!counts) return 0;
    for(size_t i=0;i<n;++i) {
        uint16_t entry=in[i], s=entry&1023u; uint8_t f=(uint8_t)(entry>>10);
        if(!GreyDexVisibleForm(s,f,counts)) continue;
        if(out&&count<cap) out[count]=entry;
        ++count;
    }
    return count; /* query capacity before writing; never accept archive row as species */
}
static bool mythical(unsigned s) {
    switch(s) {
    case 151: case 251: case 385: case 386: case 489: case 490: case 491:
    case 492: case 493: case 494: case 647: case 648: case 649: return true;
    default: return false;
    }
}
size_t GreyDexCount(const uint8_t *flags,size_t n,bool completion) {
    size_t count=0;
    if(!flags||n<650) return 0;
    for(unsigned s=1;s<=GREY_NATIONAL_MAX;++s)
        if(flags[s]&&(!completion||!mythical(s))) ++count;
    return count;
}
bool GreyDexComplete(const uint8_t *caught,size_t n) {
    return GreyDexCount(caught,n,true)==GREY_STOCK_COMPLETION;
}
bool GreyPersonalFile(uint16_t s,uint8_t f,uint8_t count,uint16_t first,
                      uint16_t archiveCount,uint16_t *out) {
    if(!out||!GreyDexVisible(s)||count==0||f>=count) return false;
    /* Special forms with first==0 retain the base personal record; graphics/form logic is separate. */
    unsigned file=(f&&first)?(unsigned)first+f-1:s;
    if(file>=archiveCount||file>UINT16_MAX) return false;
    *out=(uint16_t)file; return true;
}
bool GreyMapType(GreyTypeDomain d,uint8_t x,uint8_t *out) {
    if(!out) return false;
    switch(d) {
    case GREY_TYPE_STOCK: if(x>GREY_TYPE_NULL) return false; break;
    case GREY_TYPE_FORK_TYPED: if(x>GREY_FORK_FAIRY) return false;
        if(x==GREY_FORK_FAIRY) x=GREY_TYPE_FAIRY;
        break;
    case GREY_TYPE_OWNER: if(x>GREY_TYPE_FAIRY) return false; break;
    default: return false;
    }
    *out=x; return true;
}
bool GreyMapChart(const uint8_t src[324],uint8_t dst[361]) {
    if(!src||!dst) return false;
    for(unsigned i=0;i<324;i++) if(src[i]!=0&&src[i]!=2&&src[i]!=4&&src[i]!=8) return false;
    for(unsigned i=0;i<361;i++) dst[i]=4;
    for(unsigned a=0;a<18;a++) for(unsigned d=0;d<18;d++) {
        unsigned aa=a==17?18:a, dd=d==17?18:d;
        dst[aa*19+dd]=src[a*18+d];
    }
    return true;
}
bool GreyPixieReservation(uint16_t item,uint16_t itemCount,uint8_t effect,
                          uint16_t linkedCount,const uint8_t occupied[256],bool registered) {
    /* A free data number is not a linked engine feature. No guessed effect IDs. */
    return occupied && item==GREY_PIXIE_ITEM && itemCount==GREY_PIXIE_ITEM &&
           effect!=0 && effect<linkedCount && linkedCount<=256 &&
           !occupied[effect] && registered;
}
uint8_t GreyPlateType(uint16_t item) {
    static const uint8_t plate[16]={9,10,12,11,14,1,3,4,2,13,6,5,7,15,16,8};
    if(item==GREY_PIXIE_ITEM) return GREY_TYPE_FAIRY;
    if(item>=298&&item<=313) return plate[item-298];
    return 0;
}
uint8_t GreyArceusForm(uint16_t item) {
    uint8_t type=GreyPlateType(item); return type==GREY_TYPE_FAIRY?17:type;
}
bool GreyJudgmentType(uint16_t item,bool sameMon,bool usable,uint8_t *out) {
    if(!out||!sameMon||!usable) return false;
    *out=GreyPlateType(item); return true;
}
