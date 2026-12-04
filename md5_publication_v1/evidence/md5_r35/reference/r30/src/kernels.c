#include <stdint.h>
#include <stddef.h>
typedef struct {uint64_t visited, stage_survivors, full_checks, matches, first; uint64_t checksum;} Stats;
typedef struct {uint32_t h[4], q46,q61,c49,a48,b48,a47;} Context;
static inline uint32_t rol(uint32_t u,int s){return (u<<s)|(u>>(32-s));}
static inline int equal4(const uint32_t*a,const uint32_t*b){return a[0]==b[0]&&a[1]==b[1]&&a[2]==b[2]&&a[3]==b[3];}


__attribute__((noinline)) void full_1(uint32_t x,uint32_t*out){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x00008000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+8u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
uint32_t q62=q61+rol(q58+(q60^(q61|~q59))+0u+0xbd3af235u,10);
uint32_t q63=q62+rol(q59+(q61^(q62|~q60))+0u+0x2ad7d2bbu,15);
uint32_t q64=q63+rol(q60+(q62^(q63|~q61))+0u+0xeb86d391u,21);
out[0]=q61+0x67452301u;
out[1]=q64+0xefcdab89u;
out[2]=q63+0x98badcfeu;
out[3]=q62+0x10325476u;}

static inline uint32_t prefix_1_43(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
return q43;}

void scan_1_43(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x00008000u); uint32_t v44=c->a48-(c->b48^v45); uint32_t want=c->a47-(c->q46^v45^v44);
uint32_t got=prefix_1_43(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_1(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_1_44(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
return q44;}

void scan_1_44(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x00008000u); uint32_t want=c->a48-(c->b48^v45);
uint32_t got=prefix_1_44(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_1(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_1_45(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
return q45;}

void scan_1_45(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->c49-(x+0x00008000u);
uint32_t got=prefix_1_45(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_1(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_1_46(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
return q46;}

void scan_1_46(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q46;
uint32_t got=prefix_1_46(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_1(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_1_61(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00008000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+8u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00008000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+8u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+8u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00008000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x00008000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+8u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
return q61;}

void scan_1_61(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q61;
uint32_t got=prefix_1_61(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_1(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

void scan_1_64(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t h[4];r->visited++;r->full_checks++;full_1((uint32_t)n,h);
if(equal4(h,c->h)){r->stage_survivors++;r->matches++;if(r->first==UINT64_MAX)r->first=n;r->checksum+=n;if(stop)break;}
}
}

__attribute__((noinline)) void full_2(uint32_t x,uint32_t*out){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x00800000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+16u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
uint32_t q62=q61+rol(q58+(q60^(q61|~q59))+0u+0xbd3af235u,10);
uint32_t q63=q62+rol(q59+(q61^(q62|~q60))+0u+0x2ad7d2bbu,15);
uint32_t q64=q63+rol(q60+(q62^(q63|~q61))+0u+0xeb86d391u,21);
out[0]=q61+0x67452301u;
out[1]=q64+0xefcdab89u;
out[2]=q63+0x98badcfeu;
out[3]=q62+0x10325476u;}

static inline uint32_t prefix_2_43(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
return q43;}

void scan_2_43(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x00800000u); uint32_t v44=c->a48-(c->b48^v45); uint32_t want=c->a47-(c->q46^v45^v44);
uint32_t got=prefix_2_43(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_2(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_2_44(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
return q44;}

void scan_2_44(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x00800000u); uint32_t want=c->a48-(c->b48^v45);
uint32_t got=prefix_2_44(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_2(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_2_45(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
return q45;}

void scan_2_45(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->c49-(x+0x00800000u);
uint32_t got=prefix_2_45(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_2(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_2_46(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
return q46;}

void scan_2_46(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q46;
uint32_t got=prefix_2_46(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_2(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_2_61(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x00800000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+16u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x00800000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+16u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+16u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x00800000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x00800000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+16u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
return q61;}

void scan_2_61(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q61;
uint32_t got=prefix_2_61(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_2(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

void scan_2_64(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t h[4];r->visited++;r->full_checks++;full_2((uint32_t)n,h);
if(equal4(h,c->h)){r->stage_survivors++;r->matches++;if(r->first==UINT64_MAX)r->first=n;r->checksum+=n;if(stop)break;}
}
}

__attribute__((noinline)) void full_3(uint32_t x,uint32_t*out){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x80000000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+24u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
uint32_t q62=q61+rol(q58+(q60^(q61|~q59))+0u+0xbd3af235u,10);
uint32_t q63=q62+rol(q59+(q61^(q62|~q60))+0u+0x2ad7d2bbu,15);
uint32_t q64=q63+rol(q60+(q62^(q63|~q61))+0u+0xeb86d391u,21);
out[0]=q61+0x67452301u;
out[1]=q64+0xefcdab89u;
out[2]=q63+0x98badcfeu;
out[3]=q62+0x10325476u;}

static inline uint32_t prefix_3_43(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
return q43;}

void scan_3_43(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x80000000u); uint32_t v44=c->a48-(c->b48^v45); uint32_t want=c->a47-(c->q46^v45^v44);
uint32_t got=prefix_3_43(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_3(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_3_44(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
return q44;}

void scan_3_44(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-(x+0x80000000u); uint32_t want=c->a48-(c->b48^v45);
uint32_t got=prefix_3_44(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_3(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_3_45(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
return q45;}

void scan_3_45(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->c49-(x+0x80000000u);
uint32_t got=prefix_3_45(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_3(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_3_46(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
return q46;}

void scan_3_46(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q46;
uint32_t got=prefix_3_46(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_3(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_3_61(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+(x+0x80000000u)+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+0u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+24u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+0u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+(x+0x80000000u)+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+24u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+24u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+0u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+(x+0x80000000u)+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+(x+0x80000000u)+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+24u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+0u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
return q61;}

void scan_3_61(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q61;
uint32_t got=prefix_3_61(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_3(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

void scan_3_64(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t h[4];r->visited++;r->full_checks++;full_3((uint32_t)n,h);
if(equal4(h,c->h)){r->stage_survivors++;r->matches++;if(r->first==UINT64_MAX)r->first=n;r->checksum+=n;if(stop)break;}
}
}

__attribute__((noinline)) void full_4(uint32_t x,uint32_t*out){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+x+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+32u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+128u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
uint32_t q62=q61+rol(q58+(q60^(q61|~q59))+0u+0xbd3af235u,10);
uint32_t q63=q62+rol(q59+(q61^(q62|~q60))+0u+0x2ad7d2bbu,15);
uint32_t q64=q63+rol(q60+(q62^(q63|~q61))+0u+0xeb86d391u,21);
out[0]=q61+0x67452301u;
out[1]=q64+0xefcdab89u;
out[2]=q63+0x98badcfeu;
out[3]=q62+0x10325476u;}

static inline uint32_t prefix_4_43(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
return q43;}

void scan_4_43(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-x; uint32_t v44=c->a48-(c->b48^v45); uint32_t want=c->a47-(c->q46^v45^v44);
uint32_t got=prefix_4_43(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_4(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_4_44(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
return q44;}

void scan_4_44(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t v45=c->c49-x; uint32_t want=c->a48-(c->b48^v45);
uint32_t got=prefix_4_44(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_4(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_4_45(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
return q45;}

void scan_4_45(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->c49-x;
uint32_t got=prefix_4_45(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_4(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_4_46(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
return q46;}

void scan_4_46(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q46;
uint32_t got=prefix_4_46(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_4(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

static inline uint32_t prefix_4_61(uint32_t x){uint32_t qm3=0x67452301u, q0=0xefcdab89u, qm1=0x98badcfeu, qm2=0x10325476u;
uint32_t q1=q0+rol(qm3+((q0&qm1) | (~q0&qm2))+x+0xd76aa478u,7);
uint32_t q2=q1+rol(qm2+((q1&q0) | (~q1&qm1))+128u+0xe8c7b756u,12);
uint32_t q3=q2+rol(qm1+((q2&q1) | (~q2&q0))+0u+0x242070dbu,17);
uint32_t q4=q3+rol(q0+((q3&q2) | (~q3&q1))+0u+0xc1bdceeeu,22);
uint32_t q5=q4+rol(q1+((q4&q3) | (~q4&q2))+0u+0xf57c0fafu,7);
uint32_t q6=q5+rol(q2+((q5&q4) | (~q5&q3))+0u+0x4787c62au,12);
uint32_t q7=q6+rol(q3+((q6&q5) | (~q6&q4))+0u+0xa8304613u,17);
uint32_t q8=q7+rol(q4+((q7&q6) | (~q7&q5))+0u+0xfd469501u,22);
uint32_t q9=q8+rol(q5+((q8&q7) | (~q8&q6))+0u+0x698098d8u,7);
uint32_t q10=q9+rol(q6+((q9&q8) | (~q9&q7))+0u+0x8b44f7afu,12);
uint32_t q11=q10+rol(q7+((q10&q9) | (~q10&q8))+0u+0xffff5bb1u,17);
uint32_t q12=q11+rol(q8+((q11&q10) | (~q11&q9))+0u+0x895cd7beu,22);
uint32_t q13=q12+rol(q9+((q12&q11) | (~q12&q10))+0u+0x6b901122u,7);
uint32_t q14=q13+rol(q10+((q13&q12) | (~q13&q11))+0u+0xfd987193u,12);
uint32_t q15=q14+rol(q11+((q14&q13) | (~q14&q12))+32u+0xa679438eu,17);
uint32_t q16=q15+rol(q12+((q15&q14) | (~q15&q13))+0u+0x49b40821u,22);
uint32_t q17=q16+rol(q13+((q16&q14) | (q15&~q14))+128u+0xf61e2562u,5);
uint32_t q18=q17+rol(q14+((q17&q15) | (q16&~q15))+0u+0xc040b340u,9);
uint32_t q19=q18+rol(q15+((q18&q16) | (q17&~q16))+0u+0x265e5a51u,14);
uint32_t q20=q19+rol(q16+((q19&q17) | (q18&~q17))+x+0xe9b6c7aau,20);
uint32_t q21=q20+rol(q17+((q20&q18) | (q19&~q18))+0u+0xd62f105du,5);
uint32_t q22=q21+rol(q18+((q21&q19) | (q20&~q19))+0u+0x02441453u,9);
uint32_t q23=q22+rol(q19+((q22&q20) | (q21&~q20))+0u+0xd8a1e681u,14);
uint32_t q24=q23+rol(q20+((q23&q21) | (q22&~q21))+0u+0xe7d3fbc8u,20);
uint32_t q25=q24+rol(q21+((q24&q22) | (q23&~q22))+0u+0x21e1cde6u,5);
uint32_t q26=q25+rol(q22+((q25&q23) | (q24&~q23))+32u+0xc33707d6u,9);
uint32_t q27=q26+rol(q23+((q26&q24) | (q25&~q24))+0u+0xf4d50d87u,14);
uint32_t q28=q27+rol(q24+((q27&q25) | (q26&~q25))+0u+0x455a14edu,20);
uint32_t q29=q28+rol(q25+((q28&q26) | (q27&~q26))+0u+0xa9e3e905u,5);
uint32_t q30=q29+rol(q26+((q29&q27) | (q28&~q27))+0u+0xfcefa3f8u,9);
uint32_t q31=q30+rol(q27+((q30&q28) | (q29&~q28))+0u+0x676f02d9u,14);
uint32_t q32=q31+rol(q28+((q31&q29) | (q30&~q29))+0u+0x8d2a4c8au,20);
uint32_t q33=q32+rol(q29+(q32^q31^q30)+0u+0xfffa3942u,4);
uint32_t q34=q33+rol(q30+(q33^q32^q31)+0u+0x8771f681u,11);
uint32_t q35=q34+rol(q31+(q34^q33^q32)+0u+0x6d9d6122u,16);
uint32_t q36=q35+rol(q32+(q35^q34^q33)+32u+0xfde5380cu,23);
uint32_t q37=q36+rol(q33+(q36^q35^q34)+128u+0xa4beea44u,4);
uint32_t q38=q37+rol(q34+(q37^q36^q35)+0u+0x4bdecfa9u,11);
uint32_t q39=q38+rol(q35+(q38^q37^q36)+0u+0xf6bb4b60u,16);
uint32_t q40=q39+rol(q36+(q39^q38^q37)+0u+0xbebfbc70u,23);
uint32_t q41=q40+rol(q37+(q40^q39^q38)+0u+0x289b7ec6u,4);
uint32_t q42=q41+rol(q38+(q41^q40^q39)+x+0xeaa127fau,11);
uint32_t q43=q42+rol(q39+(q42^q41^q40)+0u+0xd4ef3085u,16);
uint32_t q44=q43+rol(q40+(q43^q42^q41)+0u+0x04881d05u,23);
uint32_t q45=q44+rol(q41+(q44^q43^q42)+0u+0xd9d4d039u,4);
uint32_t q46=q45+rol(q42+(q45^q44^q43)+0u+0xe6db99e5u,11);
uint32_t q47=q46+rol(q43+(q46^q45^q44)+0u+0x1fa27cf8u,16);
uint32_t q48=q47+rol(q44+(q47^q46^q45)+0u+0xc4ac5665u,23);
uint32_t q49=q48+rol(q45+(q47^(q48|~q46))+x+0xf4292244u,6);
uint32_t q50=q49+rol(q46+(q48^(q49|~q47))+0u+0x432aff97u,10);
uint32_t q51=q50+rol(q47+(q49^(q50|~q48))+32u+0xab9423a7u,15);
uint32_t q52=q51+rol(q48+(q50^(q51|~q49))+0u+0xfc93a039u,21);
uint32_t q53=q52+rol(q49+(q51^(q52|~q50))+0u+0x655b59c3u,6);
uint32_t q54=q53+rol(q50+(q52^(q53|~q51))+0u+0x8f0ccc92u,10);
uint32_t q55=q54+rol(q51+(q53^(q54|~q52))+0u+0xffeff47du,15);
uint32_t q56=q55+rol(q52+(q54^(q55|~q53))+128u+0x85845dd1u,21);
uint32_t q57=q56+rol(q53+(q55^(q56|~q54))+0u+0x6fa87e4fu,6);
uint32_t q58=q57+rol(q54+(q56^(q57|~q55))+0u+0xfe2ce6e0u,10);
uint32_t q59=q58+rol(q55+(q57^(q58|~q56))+0u+0xa3014314u,15);
uint32_t q60=q59+rol(q56+(q58^(q59|~q57))+0u+0x4e0811a1u,21);
uint32_t q61=q60+rol(q57+(q59^(q60|~q58))+0u+0xf7537e82u,6);
return q61;}

void scan_4_61(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t x=(uint32_t)n; r->visited++; uint32_t want=c->q61;
uint32_t got=prefix_4_61(x);
if(got!=want) continue;
r->stage_survivors++; r->full_checks++;
uint32_t h[4]; full_4(x,h);
if(equal4(h,c->h)){r->matches++; if(r->first==UINT64_MAX)r->first=n;r->checksum+=n; if(stop)break;}
}
}

void scan_4_64(uint64_t begin,uint64_t end,const Context*c,int stop,Stats*r){
*r=(Stats){0,0,0,0,UINT64_MAX,0};
for(uint64_t n=begin;n<end;n++){uint32_t h[4];r->visited++;r->full_checks++;full_4((uint32_t)n,h);
if(equal4(h,c->h)){r->stage_survivors++;r->matches++;if(r->first==UINT64_MAX)r->first=n;r->checksum+=n;if(stop)break;}
}
}
