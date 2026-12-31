/* Original boundary regression, using previously checked stock form counts/offsets. */
#include "grey_dex_pixie_contract.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#define CHECK(x) do{ ++checks; assert(x); }while(0)
static unsigned long checks;
static const struct {unsigned species, count;} forms[]={{201,28},{351,4},{386,4},{412,3},{413,3},{421,2},{422,2},{423,2},{479,6},{487,2},{492,2},{493,17},{550,2},{555,2},{585,4},{586,4},{641,2},{642,2},{645,2},{646,3},{647,2},{648,2},{649,5}};
static const struct {unsigned species, alternates, stock, fork;} alt[]={{351,3,697,734},{386,3,685,722},{413,2,688,725},{479,5,692,729},{487,1,691,728},{492,1,690,727},{550,1,700,738},{555,1,701,739},{641,1,706,744},{642,1,707,745},{645,1,708,746},{646,2,703,741},{647,1,705,743},{648,1,702,740}};
int main(void) {
    uint8_t count[650]={0}, flags[827]={0}, occupancy[256]={0};
    uint8_t before[324],after[361],type;
    uint16_t out;
    for(unsigned i=1;i<=649;i++) count[i]=1;
    for(unsigned i=0;i<sizeof(forms)/sizeof(forms[0]);i++) count[forms[i].species]=forms[i].count;
    for(unsigned i=0;i<65536;i++) {
        CHECK(GreyDexVisible(i)==(i>=1&&i<=649));
        unsigned s=i&1023u,f=i>>10; bool ex=s>=1&&s<=649&&f<count[s];
        uint16_t input=i, output=0xffff;
        CHECK(GreyDexFilter(&input,1,count,&output,1)==(size_t)ex);
        CHECK(output==(ex?input:0xffff));
    }
    CHECK(!GreyDexVisibleForm(493,17,count)); count[493]=18;
    CHECK(GreyDexVisibleForm(493,17,count)); CHECK(!GreyDexVisibleForm(493,18,count));
    uint16_t packed[]={649,650,493|(17u<<10),0,646|(2u<<10),646|(3u<<10)};
    uint16_t filt[4]={0,0,0,0x9876};
    CHECK(GreyDexFilter(packed,6,count,NULL,0)==3);
    CHECK(GreyDexFilter(packed,6,count,filt,3)==3);
    CHECK(filt[0]==649&&filt[1]==packed[2]&&filt[2]==packed[4]&&filt[3]==0x9876);
    memset(flags,1,sizeof(flags));
    CHECK(GreyDexCount(flags,sizeof(flags),false)==649);
    CHECK(GreyDexCount(flags,sizeof(flags),true)==636);
    CHECK(GreyDexComplete(flags,sizeof(flags)));
    flags[649]=0;CHECK(GreyDexComplete(flags,sizeof(flags)));
    flags[648]=0;CHECK(GreyDexComplete(flags,sizeof(flags)));
    flags[1]=0;CHECK(!GreyDexComplete(flags,sizeof(flags)));
    CHECK(GreyDexCount(flags,649,false)==0);
    for(unsigned i=0;i<sizeof(alt)/sizeof(alt[0]);i++) {
        for(unsigned j=1;j<=alt[i].alternates;j++) {
            CHECK(GreyPersonalFile(alt[i].species,j,alt[i].alternates+1,alt[i].stock,710,&out));
            CHECK(out==alt[i].stock+j-1&&out>649);
            CHECK(GreyPersonalFile(alt[i].species,j,alt[i].alternates+1,alt[i].fork,827,&out));
            CHECK(out==alt[i].fork+j-1&&out>649);
        }
        CHECK(!GreyPersonalFile(alt[i].species,alt[i].alternates+1,alt[i].alternates+1,alt[i].fork,827,&out));
    }
    CHECK(GreyPersonalFile(493,17,18,0,827,&out)&&out==493);
    CHECK(!GreyPersonalFile(650,0,1,0,827,&out));
    CHECK(!GreyPersonalFile(646,2,3,826,827,&out));
    for(unsigned i=0;i<256;i++) {
        CHECK(GreyMapType(GREY_TYPE_STOCK,i,&type)==(i<=17));
        if(i<=17) CHECK(type==i);
        CHECK(GreyMapType(GREY_TYPE_FORK_TYPED,i,&type)==(i<=17));
        if(i<=17) CHECK(type==(i==17?18:i));
        CHECK(GreyMapType(GREY_TYPE_OWNER,i,&type)==(i<=18));
        if(i<=18) CHECK(type==i);
    }
    const uint8_t legal[4]={0,2,4,8};
    for(unsigned i=0;i<324;i++) before[i]=legal[(i*7+i/18)%4];
    CHECK(GreyMapChart(before,after));
    for(unsigned a=0;a<19;a++)for(unsigned d=0;d<19;d++) {
        CHECK(after[a*19+d]==((a==17||d==17)?4:before[(a==18?17:a)*18+(d==18?17:d)]));
    }
    before[1]=255; CHECK(!GreyMapChart(before,after));
    occupancy[147]=1;
    CHECK(!GreyPixieReservation(639,639,147,256,occupancy,true));
    CHECK(!GreyPixieReservation(639,639,148,148,occupancy,true));
    CHECK(!GreyPixieReservation(639,639,148,149,occupancy,false));
    CHECK(!GreyPixieReservation(113,639,148,149,occupancy,true));
    CHECK(!GreyPixieReservation(537,639,148,149,occupancy,true));
    CHECK(GreyPixieReservation(639,639,148,149,occupancy,true)); /* synthetic only */
    const uint8_t expected[16]={9,10,12,11,14,1,3,4,2,13,6,5,7,15,16,8};
    for(unsigned i=0;i<65536;i++) {
        uint8_t e=i==639?18:(i>=298&&i<=313?expected[i-298]:0);
        CHECK(GreyPlateType(i)==e);CHECK(GreyArceusForm(i)==(e==18?17:e));
        for(unsigned gates=0;gates<4;gates++) {
            uint8_t actual=255; bool ok=GreyJudgmentType(i,(gates&1)!=0,(gates&2)!=0,&actual);
            CHECK(ok==(gates==3));CHECK(actual==(gates==3?e:255));
        }
    }
    printf("PASS %lu original standalone boundary checks\n",checks);
    return 0;
}
