// Members of an actual P0 tiling sharing a translated origin force the entire
// marked 16-orthant vertex there. Independent of the shared-shell solver.
#include "whole.inc"
struct Vertex:Whole{
    Vertex(string a):Whole(a){}
    void filtered(ostream& stream){
        B anchors=0;for(int j=0;j<count;j++)if(pool[j].t==zero)anchors|=unit(j);
        Set allowed;
        for(auto &s:seeds){
            B x=0;
            for(int j=0;j<4;j++)x|=unit(ids.at({s[1<<j],zero}));
            need((images(x)[1]&anchors)==x,"zero seed did not inherit the four contacts");
            allowed.insert(x);
        }
        need(allowed.size()==seeds.size(),"duplicate");
        Set take;size_t fixed=upper.size();
        ofstream logs(label+".omit");
        for(B x:upper){
            if(!(x&anchors)||allowed.contains(x&anchors))take.insert(x);
            else logs<<hexid(x)<<" "<<hexid(x&anchors)<<" 0\n";
        }
        size_t direct=fixed-take.size();
        // Inductively intersect with images of this upper set. An admitted
        // whole-space type must have an admitted predecessor at each step.
        for(int depth=1;;depth++){
            Set reach;
            for(B x:take)for(B y:images(x))if(take.contains(y))reach.insert(y);
            if(reach.size()==take.size())break;
            for(B x:take)if(!reach.contains(x))logs<<hexid(x)<<" "<<hexid(x&anchors)<<" "<<depth<<"\n";
            take.swap(reach);
        }
        for(auto &[x,v]:lower)need(take.contains(x),"missing infinite witness");
        size_t attained=lower.size();
        for(B b:finite){need(take.contains(b),"missing finite witness");attained+=!lower.contains(b);}
        logs.close();need(bool(logs),"logs");
        cout<<label<<" orthant-filter "<<fixed<<" minus "<<direct<<" minus "<<fixed-direct-take.size()<<" = "<<take.size()<<"; reached "<<attained<<endl;
        stream<<label<<"\t"<<firstP0<<"\t"<<numPartial<<"\t"<<finite.size()<<"\t"<<seeds.size()<<"\t"<<fixed<<"\t"<<direct<<"\t"<<fixed-direct-take.size()<<"\t"<<attained<<"\t"<<take.size()<<"\t"<<take.size()-attained<<endl;
    }
};
int main(int argc,char**argv)try{
    group();ofstream out("stars.tsv"),base("global.tsv");
    out<<"label\tP0_candidates\tall_finite_lists\tfinite_complete\tseeds\traw_upper\tfailed_corner\tfailed_ancestry\tattained\tupper\tgap\n";
    for(int a=1;a<argc;a++){
        Vertex x(argv[a]);x.ceiling();x.interior();x.orthants();x.export_proof(base);x.filtered(out);
    }
    out.close();base.close();need(bool(base)&&bool(out),"write");
    return 0;
}catch(const exception& e){cerr<<e.what()<<endl;return 1;}
