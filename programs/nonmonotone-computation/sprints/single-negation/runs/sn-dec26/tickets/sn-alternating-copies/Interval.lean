import Std

/- Costed positive circuits. A pool contains the semantic wires currently
   available. Adding one binary gate keeps every earlier wire available. -/
namespace Alternating

abbrev Wire (X : Type) := X → Prop
abbrev Pool (X : Type) := Wire X → Prop
abbrev Word (I : Type) := I → Prop
abbrev Gate (I : Type) := Wire (Word I)

variable {X Y I C : Type}

def combine (op : Bool) (p q : Wire X) : Wire X :=
  fun x => if op then p x ∧ q x else p x ∨ q x

inductive Build (A : Pool X) : Nat → Pool X → Prop where
  | start : Build A 0 A
  | step {n : Nat} {B : Pool X} {p q : Wire X}
      (prev : Build A n B) (hp : B p) (hq : B q) (op : Bool) :
      Build A (n+1) (fun r => B r ∨ r = combine op p q)

def Cost (A : Pool X) (k : Nat) (p : Wire X) :=
  ∃ n B, n ≤ k ∧ Build A n B ∧ B p

def Bank (A : Pool X) (k : Nat) (P : X → Word I) :=
  ∃ n B, n ≤ k ∧ Build A n B ∧ ∀ i, B (fun x => P x i)

def inputs (I : Type) : Pool (Word I) :=
  fun h => (∃ p : Prop, h = fun _ => p) ∨ ∃ i, h = fun x => x i

def flip (z : Word I) : Word I := fun i => ¬z i

theorem keep {A B : Pool X} {k : Nat} (s : Build A k B)
    {p : Wire X} (h : A p) : B p := by
  induction s with
  | start => exact h
  | step _ _ _ _ ih => exact Or.inl ih

/-- Substitution into an already built circuit. This also applies to
    dualization, which exchanges the binary operations. -/
theorem transfer {A B : Pool X} {E F : Pool Y} {k j : Nat}
    (s : Build A k B) (t : Build E j F) (τ : Wire X → Wire Y)
    (gate : ∀ op p q, ∃ v, τ (combine op p q) = combine v (τ p) (τ q))
    (init : ∀ p, A p → F (τ p)) :
    ∃ G, Build E (j+k) G ∧ ∀ p, B p → G (τ p) := by
  induction s with
  | start => exact ⟨F,t,init⟩
  | @step n D p q _ hp hq op ih =>
    obtain ⟨G,prev,h⟩ := ih
    obtain ⟨v,e⟩ := gate op p q
    refine ⟨_,Build.step prev (h _ hp) (h _ hq) v,?_⟩
    rintro r (hr | rfl)
    · exact Or.inl (h _ hr)
    exact Or.inr e

theorem append {A B C' : Pool X} {k j : Nat}
    (s : Build A j B) (t : Build A k C') :
    ∃ D, Build A (j+k) D ∧ (∀ p, B p → D p) ∧ (∀ p, C' p → D p) := by
  have u := transfer t (Build.start (A := B)) id
    (fun op _ _ => ⟨op,rfl⟩) (fun _ hp => keep s hp)
  obtain ⟨D,b,h⟩ := u
  obtain ⟨E,e,he⟩ := transfer b s id (fun op _ _ => ⟨op,rfl⟩) (fun _ hp => hp)
  rw [Nat.zero_add] at e
  exact ⟨E,e,fun _ hp => he _ (keep b hp),fun _ hp => he _ (h _ hp)⟩

theorem pricedGate {A : Pool X} {p q : Wire X} {k j : Nat}
    (hp : Cost A k p) (hq : Cost A j q) (op : Bool) :
    Cost A (k+j+1) (combine op p q) := by
  obtain ⟨u,B,ub,s,h⟩ := hp
  obtain ⟨v,C',vb,t,g⟩ := hq
  obtain ⟨_,r,i,l⟩ := append s t
  exact ⟨u+v+1,_,by omega,Build.step r (i _ h) (l _ g) op,Or.inr rfl⟩

theorem free {A : Pool X} {p : Wire X} (hp : A p) : Cost A 0 p :=
  ⟨0,A,by omega,Build.start,hp⟩

theorem raise {A : Pool X} {p : Wire X} {k j : Nat}
    (h : Cost A k p) (le : k ≤ j) : Cost A j p := by
  obtain ⟨u,B,b,s,hp⟩ := h
  exact ⟨u,B,by omega,s,hp⟩

/-- The labels distinguish every required positive from every required
    negative. A binary positive circuit over those labels suffices. -/
theorem table (l : List I) (A : Pool X) (P : X → Word I)
    (bits : ∀ i, A (fun x => P x i)) (const : ∀ p : Prop, A (fun _ => p))
    (yes no : Wire X)
    (diff : ∀ x y, yes x → no y → ∃ i ∈ l, P x i ∧ ¬P y i) :
    ∃ h, Cost A (2^(l.length+1)-2) h ∧
      (∀ x, yes x → h x) ∧ ∀ y, no y → ¬h y := by
  classical
  induction l generalizing yes no with
  | nil =>
    refine ⟨fun _ => ∃ x, yes x,raise (free (const _)) (Nat.zero_le _),
      fun x hit => ⟨x,hit⟩,?_⟩
    rintro y neg ⟨x,pos⟩
    obtain ⟨_,bad,_⟩ := diff x y pos neg
    simp at bad
  | cons i l ih =>
    obtain ⟨f,hf,fy,fn⟩ := ih (fun x => yes x ∧ ¬P x i) no (by
      intro x y pos neg
      obtain ⟨j,mem,u,v⟩ := diff x y pos.1 neg
      exact ⟨j,(List.mem_cons.mp mem).resolve_left
        (fun e => pos.2 (e ▸ u)),u,v⟩)
    obtain ⟨g,hg,gy,gn⟩ := ih yes (fun y => no y ∧ P y i) (by
      intro x y pos neg
      obtain ⟨j,mem,u,v⟩ := diff x y pos neg.1
      exact ⟨j,(List.mem_cons.mp mem).resolve_left
        (fun e => v (e.symm ▸ neg.2)),u,v⟩)
    have h := pricedGate hf (pricedGate (free (bits i)) hg true) false
    refine ⟨_,raise h ?_,?_,?_⟩
    · rw [List.length_cons, Nat.pow_succ _ (l.length+1)]
      have : 2 ≤ 2^(l.length+1) := by
        rw [Nat.pow_succ]
        have := Nat.pow_pos (n := l.length) (by decide : 0 < 2)
        omega
      omega
    · intro x pos
      by_cases bit : P x i
      · exact Or.inr ⟨bit,gy _ pos⟩
      exact Or.inl (fy x ⟨pos,bit⟩)
    · intro y neg hit
      change f y ∨ P y i ∧ g y at hit
      exact hit.elim (fn y neg) (fun h => gn y ⟨neg,h.1⟩ h.2)

def sub (x y : Word I) := ∀ i, x i → y i

theorem ordered {A B : Pool X} {k : Nat} (s : Build A k B)
    {x y : X} (h : ∀ p, A p → p x → p y) : ∀ p, B p → p x → p y := by
  induction s with
  | start => exact h
  | @step _ _ p q _ hp hq op ih =>
    rintro r (hr | rfl)
    · exact ih r hr
    cases op
    · intro d
      change p x ∨ q x at d
      exact d.imp (ih p hp) (ih q hq)
    · intro d
      change p x ∧ q x at d
      exact ⟨ih p hp d.1,ih q hq d.2⟩

theorem inputUp {x y : Word I} (le : sub x y) :
    ∀ h, inputs I h → h x → h y := by
  rintro h (⟨_,rfl⟩ | ⟨i,rfl⟩)
  · exact id
  exact le i

theorem gateUp {u : Gate I} {k : Nat} (g : Cost (inputs I) k u)
    {x y : Word I} (le : sub x y) : u x → u y := by
  obtain ⟨_,_,_,s,h⟩ := g
  exact ordered s (inputUp le) _ h

def dual (u : Gate I) : Gate I := fun z => ¬u (flip z)

theorem dualCost {u : Gate I} {k : Nat} (g : Cost (inputs I) k u) :
    Cost (inputs I) k (dual u) := by
  classical
  obtain ⟨j,B,b,s,h⟩ := g
  obtain ⟨D,t,hD⟩ := transfer s (Build.start (A := inputs I)) dual (by
    intro op p q
    refine ⟨!op,?_⟩
    funext x
    by_cases e : p (flip x) <;> cases op <;> simp [dual,combine,e]) (by
    rintro h (⟨p,rfl⟩ | ⟨i,rfl⟩)
    · exact Or.inl ⟨¬p,rfl⟩
    refine Or.inr ⟨i,?_⟩
    funext x
    simp [dual,flip])
  exact ⟨_,_,by omega,t,hD _ h⟩

theorem compose {P : Word C → Word I} {u : Gate I} {j k : Nat}
    (hp : Bank (inputs C) j P) (hu : Cost (inputs I) k u) :
    Cost (inputs C) (j+k) (fun x => u (P x)) := by
  obtain ⟨n,_,bn,s,bits⟩ := hp
  obtain ⟨m,_,bm,t,h⟩ := hu
  obtain ⟨D,f,inc⟩ := transfer t s (fun q x => q (P x))
    (fun op _ _ => ⟨op,rfl⟩) (by
      rintro h (⟨p,rfl⟩ | ⟨i,rfl⟩)
      · exact keep s (Or.inl ⟨p,rfl⟩)
      exact bits i)
  exact ⟨_,_,by omega,f,inc _ h⟩

open Classical in
noncomputable def active (l : List I) (w : Word I) :=
  l.filter (fun i => decide (w i))

noncomputable def count (l : List I) (w : Word I) := (active l w).length

def gap (r t : Word I) : Word I := fun i => t i ∧ ¬r i

theorem partition (l : List I) (r t : Word I) (rt : sub r t) :
    count l r + count l (gap r t) + count l (flip t) = l.length := by
  classical
  induction l with
  | nil => simp [count,active]
  | cons i l ih =>
    simp only [count,active,List.filter_cons,gap,flip] at ih ⊢
    have := rt i
    by_cases h : r i <;> by_cases e : t i <;> simp_all <;> omega

def short (l : List I) (u : Gate I) (a : Nat) (z : Word I) :=
  ∃ s, sub s z ∧ count l s ≤ a ∧ u s

/-- The right image Q already includes complementation of the raw tuple.
    We need no bound on its cost or monotonicity. -/
structure Proofs (l : List I) (u v : Gate I) (a b : Nat)
    (P Q : X → Word I) (g : Wire X) : Prop where
  disjoint : ∀ x, sub (Q x) (flip (P x))
  cross : ∀ i j, count l i ≤ a → u i → count l j ≤ b → v j → ∃ k, i k ∧ j k
  pos : ∀ x, g x → short l u a (P x)
  neg : ∀ x, ¬g x → short l v b (Q x)

variable {l : List I} {u v : Gate I} {a b c d : Nat}
    {P Q : X → Word I} {g : Wire X}

theorem accepts (h : Proofs l u v a b P Q g)
    (hu : Cost (inputs I) c u) (x : X) (yes : g x) : u (P x) := by
  obtain ⟨_,le,_,hit⟩ := h.pos x yes
  exact gateUp hu le hit

theorem rejects (h : Proofs l u v a b P Q g)
    (hv : Cost (inputs I) c v) (x : X) (no : ¬g x) : ¬dual v (P x) := by
  obtain ⟨j,le,_,hit⟩ := h.neg x no
  exact fun bad => bad (gateUp hv (fun i t => h.disjoint x i (le i t)) hit)

theorem lower (h : Proofs l u v a b P Q g)
    {x : X} (no : ¬g x) (err : u (P x)) : a < count l (P x) := by
  apply Nat.lt_of_not_ge
  intro small
  obtain ⟨j,le,few,hit⟩ := h.neg x no
  obtain ⟨i,onR,onJ⟩ := h.cross _ _ small err few hit
  exact h.disjoint x i (le i onJ) onR

theorem upper (h : Proofs l u v a b P Q g)
    {x : X} (yes : g x) (err : ¬dual v (P x)) : b < count l (flip (P x)) := by
  apply Nat.lt_of_not_ge
  intro small
  obtain ⟨s,le,few,hit⟩ := h.pos x yes
  obtain ⟨i,onS,offT⟩ := h.cross _ _ few hit small (Classical.byContradiction err)
  exact offT (le i onS)

theorem distinguish (h : Proofs l u v a b P Q g) {x y : X}
    (yes : g x) (no : ¬g y) : ∃ i, P x i ∧ ¬P y i := by
  obtain ⟨s,le,few,hit⟩ := h.pos x yes
  obtain ⟨t,inc,sm,pass⟩ := h.neg y no
  obtain ⟨i,hs,ht⟩ := h.cross _ _ few hit sm pass
  exact ⟨i,le i hs,h.disjoint y i (inc i ht)⟩

/-- The interval may be taken in an arbitrary raw input space X. Both
    errors bracket every point of the remaining copy in label order. -/
theorem between (h : Proofs l u v a b P Q g)
    (full : ∀ i, i ∈ l) (price : a+b+1+d = l.length)
    (lo hi : X) (bad : ¬g lo) (good : g hi)
    (lowErr : u (P lo)) (highErr : ¬dual v (P hi))
    (r : Word C → X) (f : Gate C) (raw : ∀ z, g (r z) ↔ f z)
    (bank : Bank (inputs C) c (fun z => P (r z)))
    (box : ∀ z, sub (P lo) (P (r z)) ∧ sub (P (r z)) (P hi)) :
    count l (gap (P lo) (P hi)) + 1 ≤ d ∧ Cost (inputs C) (c + 2^d) f := by
  classical
  have rt : sub (P lo) (P hi) := by
    obtain ⟨s,t⟩ := box (fun _ => False)
    exact fun i p => t i (s i p)
  have one := lower h bad lowErr
  have two := upper h good highErr
  have total := partition l _ _ rt
  let w := gap (P lo) (P hi)
  have small : count l w + 1 ≤ d := by unfold w; omega
  refine ⟨small,?_⟩
  obtain ⟨n,B,bn,s,bits⟩ := bank
  have sep : ∀ x y, f x → ¬f y →
      ∃ i ∈ active l w, P (r x) i ∧ ¬P (r y) i := by
    intro x y pos neg
    obtain ⟨i,onX,offY⟩ := distinguish h ((raw x).mpr pos) (fun t => neg ((raw y).mp t))
    have hw : w i := ⟨(box x).2 i onX,fun t => offY ((box y).1 i t)⟩
    exact ⟨i,by simp [active,hw,full],onX,offY⟩
  obtain ⟨out,cost,yes,no⟩ := table (active l w) B (fun z => P (r z)) bits
    (fun p => keep s (Or.inl ⟨p,rfl⟩)) f (fun y => ¬f y) sep
  have eq : out = f := by
    funext z
    exact propext ⟨fun hit => Classical.byContradiction fun miss => no z miss hit,yes z⟩
  subst out
  obtain ⟨j,D,bj,t,fin⟩ := cost
  obtain ⟨_,seq,inc⟩ := transfer t s id (fun op _ _ => ⟨op,rfl⟩) (fun _ hp => hp)
  unfold count at small
  have power := Nat.pow_le_pow_right (by decide : 0 < 2) small
  exact ⟨_,_,Nat.add_le_add bn (Nat.le_trans bj (Nat.le_trans (Nat.sub_le _ _) power)),seq,inc _ fin⟩

abbrev Tri (C : Type) := Word C × Word C × Word C

def triple (C : Type) : Pool (Tri C) :=
  fun h => (∃ p : Prop, h = fun _ => p) ∨ ∃ i,
    h = (fun x => x.1 i) ∨ h = (fun x => x.2.1 i) ∨ h = (fun x => x.2.2 i)

def freeWord (x : Word C → Word C) := ∀ i, inputs C (fun z => x z i)

theorem restrictBank {p : Tri C → Word I} (hp : Bank (triple C) c p)
    (x y z : Word C → Word C) (hx : freeWord x) (hy : freeWord y) (hz : freeWord z) :
    Bank (inputs C) c (fun t => p (x t,y t,z t)) := by
  obtain ⟨n,_,bn,s,bits⟩ := hp
  obtain ⟨D,r,inc⟩ := transfer s (Build.start (A := inputs C))
    (fun w t => w (x t,y t,z t)) (fun op _ _ => ⟨op,rfl⟩) (by
      rintro w (⟨q,rfl⟩ | ⟨i,h⟩)
      · exact Or.inl ⟨q,rfl⟩
      rcases h with rfl | rfl | rfl
      · exact hx i
      · exact hy i
      exact hz i)
  exact ⟨_,_,by omega,r,fun i => inc _ (bits i)⟩

theorem variableFree : freeWord (id : Word C → Word C) :=
  fun i => Or.inr ⟨i,rfl⟩

theorem fixedFree (x : Word C) : freeWord (fun _ => x) :=
  fun i => Or.inl ⟨x i,rfl⟩

theorem bankUp {p : Tri C → Word I} (hp : Bank (triple C) c p)
    {x x' y y' z z' : Word C} (hx : sub x x') (hy : sub y y') (hz : sub z z') :
    sub (p (x,y,z)) (p (x',y',z')) := by
  obtain ⟨_,_,_,s,bits⟩ := hp
  intro i
  refine ordered s (x := (x,y,z)) (y := (x',y',z')) ?_ _ (bits i)
  rintro h (⟨_,rfl⟩ | ⟨j,e⟩)
  · exact id
  rcases e with rfl | rfl | rfl
  · exact hx j
  · exact hy j
  exact hz j

def bot (C : Type) : Word C := fun _ => False
def top (C : Type) : Word C := fun _ => True

def alt (f : Gate C) : Wire (Tri C) :=
  fun x => f x.1 ∨ f x.2.1 ∧ f x.2.2

theorem alternating {f : Gate C} (zero : ¬f (bot C)) (one : f (top C))
    {p q : Tri C → Word I} (h : Proofs l u v a b p q (alt f))
    (full : ∀ i, i ∈ l) (price : a+b+1+d = l.length)
    (hp : Bank (triple C) c p)
    (hu : Cost (inputs I) c u) (hv : Cost (inputs I) c v) :
    Cost (inputs C) (2*c+2^d) f := by
  classical
  by_cases bad : ∃ w, ¬f w ∧ u (p (w,bot C,bot C))
  case neg =>
    have cheap := compose (restrictBank hp id _ _ variableFree
      (fixedFree (bot C)) (fixedFree (bot C))) hu
    have eq : (fun x => u (p (x,bot C,bot C))) = f := by
      funext x
      exact propext ⟨fun t => Classical.byContradiction (fun n => bad ⟨x,n,t⟩),
        fun hit => accepts h hu _ (Or.inl hit)⟩
    exact raise (show Cost (inputs C) (c+c) f from eq ▸ cheap) (by rw [Nat.two_mul]; exact Nat.le_add_right _ _)
  obtain ⟨w,nw,low⟩ := bad
  by_cases bad : ∃ y, f y ∧ ¬dual v (p (w,y,top C))
  case neg =>
    have cheap := compose (restrictBank hp _ id _ (fixedFree w)
      variableFree (fixedFree (top C))) (dualCost hv)
    have eq : (fun x => dual v (p (w,x,top C))) = f := by
      funext x
      refine propext ⟨fun hit => Classical.byContradiction ?_,
        fun t => Classical.byContradiction (fun n => bad ⟨x,t,n⟩)⟩
      intro nx
      exact rejects h hv (w,x,top C) (by simp [alt,nw,nx]) hit
    exact raise (show Cost (inputs C) (c+c) f from eq ▸ cheap) (by rw [Nat.two_mul]; exact Nat.le_add_right _ _)
  obtain ⟨y,fy,high⟩ := bad
  have mid := between h full price (w,bot C,bot C) (w,y,top C)
    (by simp [alt,nw,zero]) (by simp [alt,fy,one]) low high (fun z => (w,y,z))
    f (fun _ => by simp [alt,fy,nw])
    (restrictBank hp _ _ id (fixedFree w) (fixedFree y) variableFree)
    (fun _ => ⟨bankUp hp (fun _ => id) (fun _ h => False.elim h) (fun _ h => False.elim h),
      bankUp hp (fun _ => id) (fun _ => id) (fun _ _ => trivial)⟩)
  exact raise mid.2 (by omega)

#print axioms table
#print axioms dualCost
#print axioms between
#print axioms alternating
end Alternating
