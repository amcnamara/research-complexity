import Std

/- One nominal substitution and variations at a single leaf.
   A parameter π ranges over arbitrary configurations of the cut wires.
   Variables of the tree are the Boolean functions of π at its leaves. -/
namespace Responses
abbrev U := Bool × Bool
abbrev G := U × U

def atU (a : U) (x : Bool) := if x then a.2 else a.1
def atG (g : G) (x y : Bool) := atU (if x then g.2 else g.1) y
def unary (f : Bool → Bool) : U := (f false, f true)
def binary (f : Bool → Bool → Bool) : G := (unary (f false), unary (f true))

@[simp] theorem evU (f : Bool → Bool) (x : Bool) : atU (unary f) x = f x := by
  cases x <;> rfl
@[simp] theorem evG (f : Bool → Bool → Bool) (x y : Bool) : atG (binary f) x y = f x y := by
  cases x <;> cases y <;> rfl

def ops : List U := [(false,false),(false,true),(true,false),(true,true)]
theorem all_ops (u : U) : u ∈ ops := by
  rcases u with ⟨x,y⟩
  cases x <;> cases y <;> decide

def merge (g : G) (a b : U) :=
  binary fun x y => atG g (atU a x) (atU b y)
def core (f : G) := ops.map fun u => binary fun x y => atU u (atG f x y)
def variations (g : G) (a b : U) :=
  (ops.map fun v => merge g v b) ++ (ops.map fun v => merge g a v)

def outside (base : List G) : List G → List G
  | [] => []
  | v :: vs =>
    if v ∈ base ∨ v ∈ vs then outside base vs else v :: outside base vs

theorem covers {v : G} (l b : List G) (h : v ∈ l) : v ∈ b ∨ v ∈ outside b l := by
  induction l with
  | nil => simp at h
  | cons a l ih =>
    rw [outside]
    rcases List.mem_cons.mp h with e|m
    · subst a
      split
      · rename_i p
        exact p.elim .inl ih
      · exact .inr (by simp)
    · rcases ih m with e|e
      · exact .inl e
      · right
        split
        · exact e
        · exact List.mem_cons_of_mem _ e

def spill (g : G) (a b : U) :=
  outside (core (merge g a b)) (variations g a b)

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
theorem four (g : G) (a b : U) : (spill g a b).length ≤ 4 := by
  rcases g with ⟨⟨i,j⟩,k,l⟩
  rcases a with ⟨x,y⟩
  rcases b with ⟨z,w⟩
  cases i <;> cases j <;> cases k <;> cases l <;>
    cases x <;> cases y <;> cases z <;> cases w <;> decide

#print axioms four


variable {Z : Type}
abbrev Val (Z : Type) := Z → Bool
def act (a : U) (x : Val Z) : Val Z := fun z => atU a (x z)
def join (g : G) (x y : Val Z) : Val Z := fun z => atG g (x z) (y z)

def summary (n : Nat) (f : Val Z) (R : Val Z → Prop) : Prop :=
  ∃ (x : Val Z) (a : U) (extra : List (Val Z)),
    (n = 0 → ∃ v, x = fun _ => v) ∧
    f = act a x ∧ extra.length ≤ 4*(n-1) ∧
    ∀ t, R t → (∃ u, t = act u x) ∨ t ∈ extra

def change (g : G) (f h : Val Z) (R S : Val Z → Prop) (t : Val Z) : Prop :=
  (∃ r, R r ∧ t = join g r h) ∨ (∃ s, S s ∧ t = join g f s)

theorem constant_child {m : Nat} {h : Val Z} {R S : Val Z → Prop} {d : Bool}
    (g : G) (left : ∀ t, R t → ∃ e, t = fun _ => e) (right : summary m h S) :
    summary m (join g (fun _ => d) h) (change g (fun _ => d) h R S) := by
  obtain ⟨y,b,L,z,rfl,size,cov⟩ := right
  refine ⟨y, unary (fun j => atG g d (atU b j)), L.map (join g (fun _ => d)),
    z, ?_, by simpa using size, ?_⟩
  · funext i
    simp [act,join]
  · rintro t (⟨t',q,rfl⟩|⟨t',q,rfl⟩)
    · obtain ⟨e,rfl⟩ := left _ q
      exact .inl ⟨unary (fun j => atG g e (atU b j)), by funext i; simp [act,join]⟩
    · rcases cov _ q with ⟨u,rfl⟩|e
      · exact .inl ⟨unary (fun j => atG g d (atU u j)), by funext i; simp [act,join]⟩
      · exact .inr (List.mem_map.mpr ⟨_,e,rfl⟩)

theorem all_constant {f : Val Z} {R : Val Z → Prop} (h : summary 0 f R) :
    (∃ d, f = fun _ => d) ∧ ∀ t, R t → ∃ v, t = fun _ => v := by
  obtain ⟨x,a,L,z,rfl,size,cov⟩ := h
  obtain ⟨d,rfl⟩ := z rfl
  refine ⟨⟨atU a d,rfl⟩, fun t ht => ?_⟩
  rcases cov _ ht with ⟨u,rfl⟩|e
  · exact ⟨atU u d,rfl⟩
  · have nil : L = [] := List.length_eq_zero_iff.mp (by omega)
    simp [nil] at e

theorem binary_step {n m : Nat} {f h : Val Z} {R S : Val Z → Prop}
    (g : G) (left : summary n f R) (right : summary m h S) :
    summary (n+m) (join g f h) (change g f h R S) := by
  by_cases hn : n = 0
  · subst n
    obtain ⟨⟨d,rfl⟩,kc⟩ := all_constant left
    rw [Nat.zero_add]
    exact constant_child g kc right
  by_cases hm : m = 0
  · subst m
    obtain ⟨⟨d,rfl⟩,kc⟩ := all_constant right
    let g' := binary (fun i j => atG g j i)
    have flip (a b : Val Z) : join g a b = join g' b a := by
      funext i
      simp [join,g']
    have comm : change g f (fun _ => d) R S = change g' (fun _ => d) f S R := by
      funext t
      simp only [change,flip,or_comm]
    rw [comm,flip]
    exact constant_child g' kc left
  obtain ⟨x,a,E,_,rfl,se,ce⟩ := left
  obtain ⟨y,b,F,_,rfl,sf,cf⟩ := right
  let eval (k : G) := join k x y
  let f₁ (u : Val Z) := join g u (act b y)
  let f₂ (v : Val Z) := join g (act a x) v
  let extra := (spill g a b).map eval ++ E.map f₁ ++ F.map f₂
  let base := eval (merge g a b)
  have surp (k : G) (hk : k ∈ variations g a b) :
      (∃ u, eval k = act u base) ∨ eval k ∈ extra := by
    rcases covers _ (core (merge g a b)) hk with h|h
    · obtain ⟨u,_,rfl⟩ := List.mem_map.mp h
      left
      exact ⟨u, by funext i; simp [eval,join,act,base]⟩
    · right
      exact List.mem_append.mpr (.inl (List.mem_append.mpr
        (.inl (List.mem_map.mpr ⟨_,h,rfl⟩))))
  refine ⟨base,unary id,extra,by omega,?_,?_,?_⟩
  · funext i
    simp [act,join,merge,base,eval]
  · simp only [extra,List.length_append,List.length_map]
    have := four g a b
    omega
  · rintro t (⟨u,hu,rfl⟩|⟨v,hv,rfl⟩)
    · rcases ce _ hu with ⟨c,rfl⟩|e
      · have eq : join g (act c x) (act b y) = eval (merge g c b) := by
          funext i
          simp [eval,join,merge,act]
        rw [eq]
        exact surp _ (List.mem_append.mpr (.inl (List.mem_map.mpr ⟨c,all_ops c,rfl⟩)))
      · exact .inr (List.mem_append.mpr (.inl (List.mem_append.mpr
          (.inr (List.mem_map.mpr ⟨u,e,rfl⟩)))))
    · rcases cf _ hv with ⟨c,rfl⟩|e
      · have eq : join g (act a x) (act c y) = eval (merge g a c) := by
          funext i
          simp [eval,join,merge,act]
        rw [eq]
        exact surp _ (List.mem_append.mpr (.inr (List.mem_map.mpr ⟨c,all_ops c,rfl⟩)))
      · exact .inr (List.mem_append.mpr (.inr (List.mem_map.mpr ⟨v,e,rfl⟩)))

inductive Tree (Z : Type)
  | pin (d : Bool)
  | port (read : Val Z)
  | node (g : G) (l r : Tree Z)

def ports : Tree Z → Nat
  | .pin _ => 0
  | .port _ => 1
  | .node _ l r => ports l + ports r

def base : Tree Z → Val Z
  | .pin d => fun _ => d
  | .port read => read
  | .node g l r => join g (base l) (base r)

def vary : Tree Z → Val Z → Prop
  | .pin _ => fun t => ∃ d, t = fun _ => d
  | .port read => fun t => t = read
  | .node g l r => change g (base l) (base r) (vary l) (vary r)

theorem compress (t : Tree Z) : summary (ports t) (base t) (vary t) := by
  induction t with
  | pin d =>
    refine ⟨fun _ => d,(false,true),[],fun _ => ⟨d,rfl⟩,?_,Nat.zero_le _,?_⟩
    · funext i
      cases d <;> rfl
    · rintro f ⟨v,rfl⟩
      exact .inl ⟨(v,v),by funext i; cases d <;> rfl⟩
  | port x =>
    refine ⟨x,unary id,[],by simp [ports],?_,Nat.zero_le _,?_⟩
    · funext i
      simp [base,act]
    · rintro _ rfl
      exact .inl ⟨unary id,by funext i; simp [act]⟩
  | node g l r hl hr => exact binary_step g hl hr

theorem response_list (t : Tree Z) :
    ∃ L : List (Val Z), L.length ≤ (if ports t = 0 then 2 else 4*ports t) ∧
      ∀ f, vary t f → f ∈ L := by
  have h := compress t
  by_cases e : ports t = 0
  · rw [e] at h
    refine ⟨[fun _ => false,fun _ => true],by simp [e],fun f hf => ?_⟩
    obtain ⟨v,rfl⟩ := (all_constant h).2 _ hf
    cases v <;> simp
  obtain ⟨x,a,L,_,_,size,cov⟩ := h
  refine ⟨(ops.map (fun i => act i x)) ++ L,?_,fun f hf => ?_⟩
  · simp only [List.length_append,List.length_map,if_neg e]
    have : ops.length = 4 := rfl
    omega
  · rcases cov _ hf with ⟨u,rfl⟩|h
    · exact List.mem_append.mpr (.inl (List.mem_map.mpr ⟨_,all_ops u,rfl⟩))
    · exact List.mem_append.mpr (.inr h)

theorem tradeoff {n c e p t g : Nat}
    (ht : t ≤ c + e + 1) (hp : p ≤ c + 2*e)
    (count : 2*n + 2 ≤ 4*p + t) (excess : e + 2*n ≤ g + 1) :
    2*n+1 ≤ 5*c+9*(g+1-2*n) := by omega

#print axioms binary_step
#print axioms compress
#print axioms response_list
#print axioms tradeoff
end Responses
