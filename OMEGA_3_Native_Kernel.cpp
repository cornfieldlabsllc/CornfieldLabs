
// CornfieldLabs LLC | Omega Infinity 2.0 | native exact arithmetic kernel
// Boost.Multiprecision arbitrary precision; OpenSSL SHA256 layer certificates.
#include <boost/multiprecision/cpp_int.hpp>
#include <openssl/sha.h>
#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <sstream>
#include <iomanip>
#include <stdexcept>
#include <chrono>
using Z=boost::multiprecision::cpp_int;
using Vec=std::vector<Z>;
using State=std::pair<Z,std::vector<Vec>>;
using Layer=std::map<State,Z>;
using Clock=std::chrono::steady_clock;
const int V[10][4]={{0,0,0,0},{0,0,0,0},{1,0,0,0},{0,1,0,0},{2,0,0,0},{0,0,1,0},{1,1,0,0},{0,0,0,1},{3,0,0,0},{0,2,0,0}};
struct Budget { size_t states,work,parents,steps=0,records=0; double seconds; Clock::time_point start=Clock::now();
 void tick(size_t n=1){steps+=n;if(steps>work||std::chrono::duration<double>(Clock::now()-start).count()>seconds)throw std::runtime_error("budget");}
 void space(size_t n){if(n>states)throw std::runtime_error("state budget");}
};
Z ipow(Z a,unsigned long n){Z b=1;while(n){if(n&1)b*=a;n>>=1;if(n)a*=a;}return b;}
Z raw(const Vec&v){return ipow(2,v[0].convert_to<unsigned long>())*ipow(3,v[1].convert_to<unsigned long>())*ipow(5,v[2].convert_to<unsigned long>())*ipow(7,v[3].convert_to<unsigned long>());}
Z canon(const Vec&v){Z r=v[0];return (r>=0?ipow(2,r.convert_to<unsigned long>()):ipow(5,(-r).convert_to<unsigned long>()))*ipow(3,v[1].convert_to<unsigned long>())*ipow(7,v[2].convert_to<unsigned long>());}
std::pair<Z,unsigned long> tail(Z a){unsigned long k=0;while(a>=10){auto s=a.str();Z b=1;for(char c:s)if(c>'1')b*=c-'0';a=b;++k;}return {a,k};}
struct Constraint {int mode;std::vector<int> scope;Vec target;Z mod;Vec zero()const{if(mode==4)return {1%mod};return Vec(mode==1||mode==2?3:4,0);}
 Vec add(Vec q,int d)const{if(mode==4){q[0]=q[0]*std::max(1,d)%mod;return q;}if(mode==1||mode==2){q[0]+=V[d][0]-V[d][2];q[1]+=V[d][1];q[2]+=V[d][3];}else for(int i=0;i<4;i++)q[i]+=V[d][i];return q;}
 bool accepts(const Vec&q)const{if(mode==0||mode==1)return q==target;if(mode==6)return *std::min_element(q.begin(),q.end())>=target[0];Z x;if(mode==4)x=q[0];else if(mode==2)x=tail(canon(q)).first;else if(mode==3)x=raw(q);else if(mode==5)x=tail(raw(q)).second;else throw std::runtime_error("mode");return std::find(target.begin(),target.end(),x)!=target.end();}
};
std::string rowjson(const State&s,const Z&w){std::ostringstream o;o<<'['<<s.first<<",[";bool a=true;for(auto&q:s.second){if(!a)o<<',';a=false;o<<'[';bool b=true;for(auto&x:q){if(!b)o<<',';b=false;o<<x;}o<<']';}o<<"],"<<w<<"]\n";return o.str();}
void report(const Layer&d){SHA256_CTX c;SHA256_Init(&c);Z sum=0;for(auto&[q,w]:d){auto row=rowjson(q,w);SHA256_Update(&c,row.data(),row.size());sum+=w;}unsigned char hash[32];SHA256_Final(hash,&c);std::ostringstream h;for(auto x:hash)h<<std::hex<<std::setw(2)<<std::setfill('0')<<(int)x;std::cout<<"L "<<d.size()<<' '<<sum<<' '<<h.str()<<'\n';}
void solve(){int n,nc,ncl;Budget b;std::cin>>n>>nc>>ncl>>b.states>>b.work>>b.parents>>b.seconds;std::vector<int> order(n),pos(n);for(int k=0;k<n;k++){std::cin>>order[k];pos[order[k]]=k;}std::vector<std::vector<int>> ds(n);for(auto&d:ds){int t;std::cin>>t;d.resize(t);for(auto&x:d)std::cin>>x;}
 std::vector<Z> closing(n,0);std::vector<std::vector<Z>> hits(n,std::vector<Z>(10,0));bool impossible=false;
 for(int j=0;j<ncl;j++){int t;std::cin>>t;if(!t)impossible=true;int end=-1;Z bit=Z(1)<<j;while(t--){int i,k;std::cin>>i>>k;end=std::max(end,pos[i]);while(k--){int d;std::cin>>d;hits[i][d]|=bit;}}if(end>=0)closing[end]|=bit;}
 std::vector<Constraint> cs(nc);std::vector<Vec> zs;std::vector<std::vector<int>> active(n),ends(n);
 for(int j=0;j<nc;j++){auto&c=cs[j];int t,k;std::cin>>c.mode>>c.mod>>t;c.target.resize(t);for(auto&x:c.target)std::cin>>x;std::cin>>k;int end=-1;while(k--){int i;std::cin>>i;c.scope.push_back(i);active[i].push_back(j);end=std::max(end,pos[i]);}zs.push_back(c.zero());if(end>=0)ends[end].push_back(j);else if(!c.accepts(zs.back()))impossible=true;}
 if(!std::cin)throw std::runtime_error("input format");Layer layer;if(!impossible)layer[{0,zs}]=1;b.space(layer.size());report(layer);
 std::vector<std::map<State,std::pair<State,int>>> parents;
 for(int k=0;k<n;k++){int i=order[k];Layer next;std::map<State,std::pair<State,int>> par;
  for(auto&[q,w]:layer)for(int d:ds[i]){b.tick();Z mask=q.first|hits[i][d];if((mask&closing[k])!=closing[k])continue;mask ^= closing[k];auto qs=q.second;for(int j:active[i])qs[j]=cs[j].add(qs[j],d);bool ok=true;for(int j:ends[k])if(!cs[j].accepts(qs[j])){ok=false;break;}if(!ok)continue;for(int j:ends[k])qs[j]=zs[j];State t={mask,qs};auto [it,fresh]=next.try_emplace(t,0);it->second+=w;if(fresh){par.emplace(t,std::make_pair(q,d));if(++b.records>b.parents)throw std::runtime_error("parent budget");b.space(next.size());}}
  layer=std::move(next);parents.push_back(std::move(par));report(layer);b.tick(0);}
 Z count=0;for(auto&[q,w]:layer)count+=w;std::cout<<"C "<<count<<' '<<b.steps<<'\n';if(count!=0){auto state=layer.begin()->first;std::vector<int>w(n);for(int k=n-1;k>=0;k--){auto p=parents[k].at(state);w[order[k]]=p.second;state=p.first;}std::cout<<"W";for(int d:w)std::cout<<' '<<d;std::cout<<'\n';}}
void convolve(){int dim,na,nb;Budget b;std::cin>>dim>>na>>nb>>b.states>>b.work>>b.parents>>b.seconds;std::vector<std::pair<Vec,Z>> a(na),c(nb);for(auto*arr:{&a,&c})for(auto&[v,w]:*arr){v.resize(dim);for(auto&x:v)std::cin>>x;std::cin>>w;}if(!std::cin)throw std::runtime_error("input");std::map<Vec,Z> result;for(auto&[x,w]:a)for(auto&[y,v]:c){b.tick();Vec z=x;for(int j=0;j<dim;j++)z[j]+=y[j];result[z]+=w*v;b.space(result.size());}for(auto&[q,w]:result){for(auto&x:q)std::cout<<x<<' ';std::cout<<w<<'\n';}}
void transport(){int n;std::cin>>n;while(n--){Vec q(3);for(auto&x:q)std::cin>>x;Z v=canon(q);Vec out(4,0);for(char x:v.str())for(int j=0;j<4;j++)out[j]+=V[x-'0'][j];for(int j=0;j<4;j++)std::cout<<out[j]<<(j==3?'\n':' ');}if(!std::cin)throw std::runtime_error("input");}
// CornfieldLabs Omega Infinity 3.0 research kernels. Exact signed coordinates.
// Native producer never bypasses Python replay. The RUP checker below is a
// separate algorithm (full unit scans, not the Python indexed implementation).
void weighted(){int n;Budget b;std::cin>>n>>b.states>>b.work>>b.parents>>b.seconds;std::map<Vec,Z> out;
 for(int i=0;i<n;i++){Vec q(3);Z w;for(auto&x:q)std::cin>>x;std::cin>>w;if(!std::cin||q[1]<0||q[2]<0||w<=0)throw std::runtime_error("bad weighted row");b.tick();Z v=canon(q);Vec z(4,0);for(char c:v.str())for(int j=0;j<4;j++)z[j]+=V[c-'0'][j];out[{z[0]-z[2],z[1],z[3]}]+=w;b.space(out.size());}for(auto&[q,w]:out)std::cout<<q[0]<<' '<<q[1]<<' '<<q[2]<<' '<<w<<'\n';}
void affine_rank(){int n,k;Budget b;std::cin>>n>>k>>b.states>>b.work>>b.parents>>b.seconds;std::map<unsigned long, Z> piv;bool contradiction=false;
 for(int i=0;i<k;i++){Z row;std::cin>>row;if(!std::cin||row<0||(row>>(n+1))!=0)throw std::runtime_error("bad affine row");Z mask=(Z(1)<<n)-1;while((row&mask)!=0){b.tick();auto p=boost::multiprecision::msb(row&mask);auto it=piv.find(p);if(it==piv.end()){piv[p]=row;b.space(piv.size());break;}row^=it->second;}if((row&mask)==0&&((row>>n)&1)!=0)contradiction=true;}
 std::cout<<piv.size()<<' '<<contradiction<<'\n';}
using Clause=std::vector<int>;
bool rup_conflict(const std::vector<Clause>&db,const Clause&c,int n,Budget&b){std::vector<int> a(n+1,0);for(int l:c){int x=std::abs(l),v=l>0?-1:1;if(a[x]&&a[x]!=v)return true;a[x]=v;}bool changed=true;while(changed){changed=false;for(const auto&cl:db){b.tick();bool sat=false;int left=0,last=0;for(int l:cl){b.tick();int v=a[std::abs(l)];if(v==(l>0?1:-1)){sat=true;break;}if(!v){left++;last=l;}}if(sat)continue;if(!left)return true;if(left==1){int x=std::abs(last);int v=last>0?1:-1;if(a[x]&&a[x]!=v)return true;if(!a[x]){a[x]=v;changed=true;}}}}return false;}
void rup(){int n,nc,np;Budget b;std::cin>>n>>nc>>np>>b.states>>b.work>>b.parents>>b.seconds;if(n<0||nc<0||np<1)throw std::runtime_error("bad proof header");b.space(size_t(nc)+np);std::vector<Clause> db;Clause last;
 for(int i=0;i<nc+np;i++){int k;std::cin>>k;if(k<0||k>n*2)throw std::runtime_error("bad clause length");Clause c(k);for(auto&l:c){std::cin>>l;if(!std::cin||l==0||l>n||l< -n)throw std::runtime_error("bad literal");}std::sort(c.begin(),c.end());c.erase(std::unique(c.begin(),c.end()),c.end());if(i>=nc&&!rup_conflict(db,c,n,b)){std::cout<<"REJECTED "<<i-nc<<'\n';return;}db.push_back(c);last=c;}
 std::cout<<(last.empty()?"VERIFIED ":"REJECTED ")<<np<<' '<<b.steps<<'\n';}
// Exact rational row reduction for invariant discovery; return primitive integer basis.
using Q=boost::multiprecision::cpp_rational;
Z gcdz(Z a,Z b){if(a<0)a=-a;if(b<0)b=-b;while(b!=0){Z r=a%b;a=b;b=r;}return a;}
void rational_nullspace(){int n,k;Budget b;std::cin>>n>>k>>b.states>>b.work>>b.parents>>b.seconds;if(n<1||k<0)throw std::runtime_error("bad rational matrix");b.space(size_t(n)*size_t(k));std::map<int,std::vector<Q>> piv;
 for(int i=0;i<k;i++){std::vector<Q> a(n);for(auto&x:a){Z v;std::cin>>v;x=Q(v);}if(!std::cin)throw std::runtime_error("matrix read");for(auto&[j,v]:piv)if(a[j]!=0){Q t=a[j];for(int l=0;l<n;l++){b.tick();a[l]-=t*v[l];}}int p=0;while(p<n&&a[p]==0)p++;if(p==n)continue;Q t=a[p];for(auto&x:a){b.tick();x/=t;}piv.emplace(p,std::move(a));}
 std::cout<<piv.size()<<'\n';for(int f=0;f<n;f++)if(!piv.count(f)){std::vector<Q>a(n);a[f]=1;for(auto it=piv.rbegin();it!=piv.rend();++it){int j=it->first;Q s=0;for(int l=j+1;l<n;l++){b.tick();s+=it->second[l]*a[l];}a[j]=-s;}Z den=1;for(auto&x:a){Z d=denominator(x);den=den/gcdz(den,d)*d;}for(int l=0;l<n;l++)std::cout<<numerator(a[l])*(den/denominator(a[l]))<<(l+1==n?'\n':' ');}}

int main(){try{std::string mode;std::cin>>mode;if(mode=="solve")solve();else if(mode=="convolve")convolve();else if(mode=="transport")transport();else if(mode=="weighted")weighted();else if(mode=="affine")affine_rank();else if(mode=="rup")rup();else if(mode=="rational")rational_nullspace();else throw std::runtime_error("unknown mode");return 0;}catch(std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
