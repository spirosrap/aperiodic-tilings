// Independent finite and whole-tiling enclosure bounds after hierarchy.
// Build P0 covers and all transitions from the local incidence geometry.
// Seeds for the lower bound are legitimate zero-anchor orthant completions.
#define JOIN_SHELLS
#include "covers.cpp"
#include <iomanip>
#include <unordered_set>
#include <unordered_map>
using B=__uint128_t;
struct Hash{size_t operator()(B b)const{
    size_t x=uint64_t(b)*0x9e3779b97f4a7c15ULL+uint64_t(b>>64);
    x^=x>>30;x*=0xbf58476d1ce4e5b9ULL;x^=x>>27;return x;
}};
using Set=unordered_set<B,Hash>;
string hexid(B q){string s(32,'0');for(int j=31;j>=0;j--){s[j]="0123456789abcdef"[q&15];q>>=4;}return s;}
int firstid(B x){return uint64_t(x)?countr_zero(uint64_t(x)):64+countr_zero(uint64_t(x>>64));}
B unit(int a){return B(1)<<a;}
struct Trail{int root;string word;};
using List=unordered_map<B,Trail,Hash>;
struct Whole:Cover{
    using M=array<B,16>;
    M innerMasks{};vector<M> outerMasks;
    using Ortho=array<int,16>;
    vector<Ortho> seeds;
    List lower;
    Set finite,upper;
    vector<int> proper;
    Whole(string key):Cover(key){
        need(count<=128 && kids[1]==T,"requires small P0 and identity 0000");
        outerMasks.resize(count);
        for(int i=0;i<16;i++){
            for(int j=0;j<16;j++){
                const auto p=family[i][j];
                if(adjacent(p))innerMasks[i]|=unit(ids.at(p));
                for(int k=0;k<count;k++){
                    const auto q=rel(kids[i],prod(dbl(pool[k]),kids[j]));
                    need(!inner.at(signmask[q.g]).count(q.t),"overlapping children");
                    if(adjacent(q))outerMasks[k][i]|=unit(ids.at(q));
                }
            }
        }
        for(auto [g,h]:seq)if(det[h]==1)proper.push_back(h);
        need(proper.size()==192,"frames");
    }
    M images(B x)const{
        M r=innerMasks;
        while(x){
            auto &a=outerMasks[firstid(x)];
            for(int i=0;i<16;i++)r[i]|=a[i];
            x&=x-1;
        }
        return r;
    }
    bool complete(B x)const{
        Word w=0;
        while(x){w|=hit[firstid(x)];x&=x-1;}
        return w==~Word(0);
    }
    size_t firstP0=0,numPartial=0;
    void ceiling(){
        enumerate();firstP0=first.size();upper.reserve(firstP0);
        for(auto &e:first){B x=0;for(int j:e)x|=unit(j);upper.insert(x);}
        first.clear();need(firstP0==upper.size(),"collision");
        cout<<"upper "<<upper.size();
        for(;;){
            Set nex;nex.reserve(min(size_t(100000),upper.size()));
            for(B b:upper)for(B y:images(b))nex.insert(y);
            for(B y:nex)if(!upper.contains(y))throw logic_error("escaping upper set");
            cout<<" "<<nex.size();
            if(nex.size()==upper.size())break;
            upper.swap(nex);
        }
        cout<<endl;
    }
    void interior(){
        Set all{B(0)};vector<B> q{0};
        for(unsigned head=0;head<q.size();++head)
            for(B x:images(q[head]))if(all.insert(x).second)q.push_back(x);
        numPartial=all.size();
        for(B b:all)if(complete(b)){
            need(upper.contains(b),"missing complete finite case");finite.insert(b);
        }
        cout<<"finite lists "<<numPartial<<" entire "<<finite.size()<<endl;
    }
    // Signs indexed by axis 0 in bit 0 for orthants ONLY. The child slot
    // table is in the usual lexicographic (axis 0 most significant) order.
    void orthants(){
        array<vector<int>,16> options;
        for(int g:proper){
            int s=0;for(int j=0;j<4;j++)if(rows[g][j]<0)s|=1<<j;
            options[s].push_back(g);
        }
        bool ok[384][384]{};
        for(int g:proper)for(int h:proper)ok[g][h]=ids.count({mul[back[g]][h],zero});
        Ortho occ;occ.fill(-1);occ[0]=id;
        array<int,16> order={0,1,2,4,8,3,5,6,9,10,12,7,11,13,14,15};
        vector<B> queue;
        unsigned tries=0;
        function<bool(int)> dfs=[&](int i){
            if(i==5)tries++;
            if(i==16){
                B x=0;
                for(int j=0;j<4;j++)x|=unit(ids.at({occ[1<<j],zero}));
                B y=images(x)[1];
                need(complete(y)&&upper.contains(y),"bad anchor enclosure");
                if(lower.emplace(y,Trail{int(seeds.size()),"1"}).second)queue.push_back(y);
                seeds.push_back(occ);
                return true;
            }
            int k=order[i];bool exists=false;
            for(int g:options[k]){
                bool good=true;
                for(int j=0;j<4;j++){
                    int o=occ[k^(1<<j)];
                    if(o!=-1&&!ok[o][g]){good=false;break;}
                }
                if(!good)continue;
                occ[k]=g;bool worked=dfs(i+1);occ[k]=-1;
                if(worked){exists=true;if(i>=5)break;}
            }
            return exists;
        };
        dfs(1);
        cout<<"orthant four-tuples "<<tries<<" completions "<<seeds.size()<<" lower "<<queue.size();
        for(size_t h=0;h<queue.size();){
            size_t after=queue.size();
            while(h<after){
                B b=queue[h++];auto v=images(b);Trail const& t=lower.at(b);
                for(int i=0;i<16;i++){
                    B y=v[i];
                    if(lower.contains(y))continue;
                    need(upper.contains(y),"lost attainable type");
                    lower.emplace(y,Trail{t.root,t.word+"0123456789abcdef"[i]});queue.push_back(y);
                }
            }
            cout<<" "<<lower.size();
        }
        cout<<endl;
    }
    void export_proof(ostream& summary){
        size_t either=lower.size();int maxlen=0;
        for(B x:finite)if(!lower.contains(x))++either;
        need(either<=upper.size(),"cardinality");
        ofstream s(label+".stars"),w(label+".globe");
        for(auto &o:seeds){
            for(int g:o)s<<int(lower_bound(proper.begin(),proper.end(),g)-proper.begin())<<" ";
            s<<"\n";
        }
        vector<B> order(upper.begin(),upper.end());sort(order.begin(),order.end());
        for(B x:order){
            w<<hexid(x)<<" "<<finite.contains(x);
            if(lower.contains(x)){
                auto const& t=lower.at(x);w<<" "<<t.root<<" "<<t.word;
                maxlen=max(maxlen,int(t.word.size()));
            }
            w<<"\n";
        }
        w.close();s.close();need(bool(w)&&bool(s),"proof write");
        summary<<label<<"\t"<<count<<"\t"<<firstP0<<"\t"<<numPartial<<"\t"<<finite.size()<<"\t"<<seeds.size()
               <<"\t"<<lower.size()<<"\t"<<either<<"\t"<<upper.size()<<"\t"<<upper.size()-either<<"\t"<<maxlen<<endl;
    }
};
int main(int argc,char** argv)try{
    group();
    ofstream out("global.tsv");
    out<<"label\tP0\tfirst_P0\tfinite_lists\tfinite_complete\tstars\tfrom_stars\trealized_lower\tupper\tgap\tmax_path\n";
    for(int j=1;j<argc;j++){
        Whole c(argv[j]);c.ceiling();c.interior();c.orthants();c.export_proof(out);
    }
    out.close();need(bool(out),"summary write failed");return 0;
}catch(const exception& ex){cerr<<ex.what()<<endl;return 1;}
