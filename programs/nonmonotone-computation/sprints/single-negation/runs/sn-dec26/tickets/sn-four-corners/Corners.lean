import Std

namespace Corners

/- A stock is the set of available signals. A step can read any signal twice
   and keeps all earlier signals. Counts are binary gates and NOT gates. -/
abbrev Signal (X : Type) := X → Prop
abbrev Stock (X : Type) := Signal X → Prop
def add {X} (L : Stock X) (v : Signal X) : Stock X := fun w => L w ∨ w = v
def op {X} (c : Bool) (a b : Signal X) : Signal X :=
  fun x => if c then a x ∧ b x else a x ∨ b x
def inv {X} (w : Signal X) : Signal X := fun x => ¬w x
def inc {X} (r : X → X → Prop) (v : Signal X) := ∀ x y, r x y → v x → v y

inductive Run {X} (L : Stock X) : Nat → Nat → Stock X → Prop
| input : Run L 0 0 L
| bin {b q M u v} (c : Bool) : Run L b q M → M u → M v →
    Run L (b+1) q (add M (op c u v))
| neg {b q M v} : Run L b q M → M v → Run L b (q+1) (add M (inv v))

variable {X Y : Type} {L M : Stock X} {N K : Stock Y}
  {b q t d : Nat} {f : Signal X}

theorem Run.keep (p : Run L b q M) : ∀ w, L w → M w := by
  induction p with
  | input => exact fun _ h => h
  | bin _ _ _ _ ih | neg _ _ ih => exact fun w h => .inl (ih w h)

theorem Run.positive (p : Run L b q M) (z : q = 0) (r : X → X → Prop)
    (h : ∀ w, L w → inc r w) : ∀ w, M w → inc r w := by
  induction p with
  | input => exact h
  | neg => contradiction
  | bin c _ ha hb ih =>
    rintro w (hw | rfl)
    · exact ih z w hw
    intro x y e
    have l := ih z _ ha x y e
    have a := ih z _ hb x y e
    cases c
    · exact Or.imp l a
    · exact fun u => ⟨l u.1,a u.2⟩

def Covers (R : X → Y → Prop) (P : Stock X) (Q : Stock Y) :=
  ∀ w, P w → ∃ v, Q v ∧ ∀ x y, R x y → (w x ↔ v y)

/-- Replay a DAG after a change of inputs, retaining earlier gates and fan-out. -/
theorem Run.copy (p : Run L b q M) (e : Run N t d K)
    (R : X → Y → Prop) (h : Covers R L K) :
    ∃ J, Run N (t+b) (d+q) J ∧ (∀ w, K w → J w) ∧ Covers R M J := by
  induction p with
  | input => exact ⟨K,e,fun _ a => a,h⟩
  | bin c _ hu hv ih =>
    obtain ⟨J,pj,kj,cov⟩ := ih
    obtain ⟨u,ju,eu⟩ := cov _ hu
    obtain ⟨v,jv,ev⟩ := cov _ hv
    refine ⟨_,.bin c pj ju jv,fun w a => .inl (kj w a),?_⟩
    rintro w (hw | rfl)
    · obtain ⟨a,bh,eq⟩ := cov _ hw
      exact ⟨a,.inl bh,eq⟩
    · exact ⟨_,.inr rfl,fun x y a => by simp only [op,eu x y a,ev x y a]⟩
  | neg _ hu ih =>
    obtain ⟨J,pj,kj,cov⟩ := ih
    obtain ⟨u,ju,eu⟩ := cov _ hu
    refine ⟨_,.neg pj ju,fun w a => .inl (kj w a),?_⟩
    rintro w (hw | rfl)
    · obtain ⟨a,bh,eq⟩ := cov _ hw
      exact ⟨a,.inl bh,eq⟩
    · exact ⟨_,.inr rfl,fun x y a => not_congr (eu x y a)⟩

theorem Run.feed (p : Run L b q M) (e : Run N t d K)
    (i : Y → X) (h : ∀ w, L w → K (w ∘ i)) :
    ∃ J, Run N (t+b) (d+q) J ∧ (∀ w, K w → J w) ∧ ∀ w, M w → J (w ∘ i) := by
  obtain ⟨J,pj,kj,cov⟩ := p.copy e (fun x y => x = i y)
    (fun w a => ⟨_,h w a,by rintro _ _ rfl; exact Iff.rfl⟩)
  refine ⟨J,pj,kj,fun w hw => ?_⟩
  obtain ⟨v,hv,eq⟩ := cov _ hw
  have a : w ∘ i = v := funext fun y => propext (eq (i y) y rfl)
  exact a.symm ▸ hv

theorem Run.split (p : Run L b q M) (o : q = 1) :
    ∃ a c P g, b = a+c ∧ Run L a 0 P ∧ P g ∧ Run (add P (inv g)) c 0 M := by
  induction p with
  | input => contradiction
  | bin k _ hu hv ih =>
    obtain ⟨a,c,P,g,e,r,h,u⟩ := ih o
    exact ⟨a,c+1,P,g,by omega,r,h,.bin k u hu hv⟩
  | @neg b q K g r h =>
    have : q = 0 := by omega
    subst q
    exact ⟨b,0,K,g,rfl,r,h,.input⟩

abbrev Word (m : Nat) := Fin m → Prop
variable {m : Nat}
def le (x y : Word m) := ∀ i, x i → y i
def raw (m : Nat) : Stock (Word m) :=
  fun w => (∃ i, w = fun x => x i) ∨ w = (fun _ => True) ∨ w = (fun _ => False)
def co (P : Stock X) : Stock (X × Prop) :=
  fun v => (∃ w, P w ∧ v = w ∘ Prod.fst) ∨ v = Prod.snd
def pad (u : Prop) : X → X × Prop := fun x => (x,u)

theorem rawInc : ∀ w, raw m w → inc le w := by
  rintro w (⟨i,rfl⟩ | rfl | rfl)
  · exact fun _ _ h => h i
  · exact fun _ _ _ h => h
  · exact fun _ _ _ h => h

theorem replay {P : Stock (Word m)} {a c : Nat} {V : Stock (Word m × Prop)}
    (r : Run (raw m) a 0 P) (g : Signal (Word m)) (hg : P g)
    (s : Run (co P) c 0 V) (H : Signal (Word m × Prop)) (hh : V H)
    (u : Prop) (hc : P (fun _ => u)) :
    ∃ J, Run (raw m) (a+c) 0 J ∧ J g ∧ J (H ∘ pad u) := by
  obtain ⟨J,pj,kj,out⟩ := s.feed r (pad u) (by
    rintro w (⟨v,hv,rfl⟩ | rfl)
    · exact hv
    · exact hc)
  exact ⟨J,pj,kj _ hg,out _ hh⟩

structure Data (m b : Nat) (f : Signal (Word m)) where
  A : Signal (Word m)
  B : Signal (Word m)
  G : Signal (Word m)
  aInc : inc le A
  fInc : inc le f
  gInc : inc le G
  law : ∀ x, f x ↔ A x ∨ (B x ∧ ¬G x)
  under : ∀ x, A x → B x
  zero : ∃ J, Run (raw m) b 0 J ∧ J G ∧ J A
  one : ∃ J, Run (raw m) b 0 J ∧ J G ∧ J B

theorem decompose {M : Stock (Word m)} {f : Signal (Word m)}
    (p : Run (raw m) b 1 M) (out : M f) (hf : inc le f) :
    Nonempty (Data m b f) := by
  obtain ⟨a,c,P,g,rfl,r,hg,s⟩ := p.split rfl
  obtain ⟨V,sv,_,cov⟩ := s.copy (Run.input (L := co P))
    (fun x y => y = (x,¬g x)) (by
      rintro w (hw | rfl)
      · exact ⟨_,.inl ⟨w,hw,rfl⟩,by rintro _ _ rfl; exact Iff.rfl⟩
      · exact ⟨_,.inr rfl,by rintro _ _ rfl; exact Iff.rfl⟩)
  rw [Nat.zero_add] at sv
  obtain ⟨H,hh,eq⟩ := cov _ out
  have pi := r.positive rfl le rawInc
  have hi := sv.positive rfl (fun x y => le x.1 y.1 ∧ (x.2 → y.2)) (by
    rintro w (⟨v,hv,rfl⟩ | rfl)
    · exact fun _ _ e => pi _ hv _ _ e.1
    · exact fun _ _ e => e.2) _ hh
  have sub : ∀ x, H (x,False) → H (x,True) :=
    fun _ => hi _ _ ⟨fun _ a => a,fun _ => trivial⟩
  refine ⟨⟨H ∘ pad False,H ∘ pad True,g,
    fun x y e => hi _ _ ⟨e,id⟩,hf,pi _ hg,?_,sub,
    replay r g hg sv H hh False (r.keep _ (.inr (.inr rfl))),
    replay r g hg sv H hh True (r.keep _ (.inr (.inl rfl)))⟩⟩
  intro x
  rw [eq x (x,¬g x) rfl]
  change H (x,¬g x) ↔ H (x,False) ∨ (H (x,True) ∧ ¬g x)
  by_cases e : g x
  · simp [e]
  · simp only [e,not_false_eq_true,and_true]
    exact ⟨.inr,fun t => t.elim (sub x) id⟩


def meet (x y : Word m) : Word m := fun i => x i ∧ y i
def joinW (x y : Word m) : Word m := fun i => x i ∨ y i
def pairRaw (m : Nat) : Stock (Word m × Word m) :=
  fun w => (∃ a, raw m a ∧ w = a ∘ Prod.fst) ∨ (∃ a, raw m a ∧ w = a ∘ Prod.snd)
def bit {f : Signal (Word m)} (D : Data m b f) : Signal (Word m × Word m) :=
  fun z => D.A (joinW z.1 z.2) ∨ f (meet z.1 z.2)

variable {m b : Nat} {f : Signal (Word m)}

theorem diagonal (D : Data m b f) (x : Word m) : bit D (x,x) ↔ f x := by
  have j : joinW x x = x := by funext i; simp [joinW]
  have l : meet x x = x := by funext i; simp [meet]
  change D.A (joinW x x) ∨ f (meet x x) ↔ f x
  rw [j,l]
  exact ⟨fun a => a.elim (fun h => (D.law x).mpr (.inl h)) id,.inr⟩

theorem bitInc (D : Data m b f) :
    inc (fun x y => le x.1 y.1 ∧ le x.2 y.2) (bit D) := by
  intro x y e
  exact Or.imp (D.aInc _ _ (fun i => Or.imp (e.1 i) (e.2 i)))
    (D.fInc _ _ (fun i a => ⟨e.1 i a.1,e.2 i a.2⟩))

theorem recover (D : Data m b f) {J : Stock (Word m × Word m)}
    (p : Run (pairRaw m) t q J) (h : J (bit D)) :
    ∃ K, Run (raw m) t q K ∧ K f := by
  obtain ⟨K,r,_,o⟩ := p.feed (Run.input (L := raw m)) (fun z => (z,z)) (by
    rintro w (⟨v,hv,rfl⟩ | ⟨v,hv,rfl⟩) <;> exact hv)
  rw [Nat.zero_add,Nat.zero_add] at r
  have e : bit D ∘ (fun z => (z,z)) = f := funext fun x => propext (diagonal D x)
  exact ⟨K,r,e ▸ o _ h⟩

def inputs (L : Stock X) (x : X → Word m) := ∀ w, raw m w → L (w ∘ x)
def vec (c : Bool) (x y : X → Word m) : X → Word m :=
  fun z i => op c (fun t => x t i) (fun t => y t i) z

theorem vectorAux (x y : X → Word m) (hx : inputs L x) (hy : inputs L y)
    (c : Bool) (l : List (Fin m)) :
    ∃ K, Run L l.length 0 K ∧ ∀ i ∈ l, K (fun z => vec c x y z i) := by
  induction l with
  | nil => exact ⟨_,.input,by simp⟩
  | cons i l ih =>
    obtain ⟨K,p,h⟩ := ih
    have a := p.keep _ (hx _ (.inl ⟨i,rfl⟩))
    have d := p.keep _ (hy _ (.inl ⟨i,rfl⟩))
    refine ⟨_,.bin c p a d,?_⟩
    intro j hj
    rcases List.mem_cons.mp hj with rfl | hl
    · exact .inr rfl
    · exact .inl (h j hl)

theorem vector (x y : X → Word m) (hx : inputs L x) (hy : inputs L y) (c : Bool) :
    ∃ K, Run L m 0 K ∧ inputs K (vec c x y) := by
  obtain ⟨K,p,h⟩ := vectorAux x y hx hy c (List.finRange m)
  rw [List.length_finRange] at p
  refine ⟨K,p,?_⟩
  rintro w (⟨i,rfl⟩ | rfl | rfl)
  · exact h i (List.mem_iff_getElem.mpr ⟨i.val,by simp,by simp⟩)
  · exact p.keep _ (hx _ (.inr (.inl rfl)))
  · exact p.keep _ (hx _ (.inr (.inr rfl)))

structure Triple (X : Type) where
  a : Signal X
  b : Signal X
  g : Signal X

def built (L : Stock X) (k : Nat) (u : Triple X) :=
  ∃ K, Run L k 0 K ∧ K u.a ∧ K u.b ∧ K u.g

def both (u v : Triple X) : Triple X :=
  ⟨op false u.a v.a,op false u.b v.b,op false u.g v.g⟩

def edge (D : Data m b f) (x y : X → Word m) : Triple X :=
  ⟨D.A ∘ vec false x y,D.B ∘ vec true x y,D.G ∘ vec true x y⟩

theorem buildEdge (D : Data m b f) (x y : X → Word m) (hx : inputs L x) (hy : inputs L y) :
    built L (2*m+2*b) (edge D x y) := by
  obtain ⟨Aj,aj,_,ha⟩ := D.zero
  obtain ⟨Bj,bj,hg,hb⟩ := D.one
  obtain ⟨P,p,h⟩ := vector x y hx hy false
  obtain ⟨R,r,_,ar⟩ := aj.feed p (vec false x y) h
  obtain ⟨Q,v,vh⟩ := vector x y hx hy true
  obtain ⟨S,s,k,vs⟩ := v.feed r id (fun w a => r.keep w a)
  obtain ⟨T,t',l,bt⟩ := bj.feed s (vec true x y) (fun w a => vs _ (vh _ a))
  rw [show 2*m+2*b = m+b+m+b by omega]
  exact ⟨T,t',l _ (k _ (ar _ ha)),bt _ hb,bt _ hg⟩

theorem buildBoth {u v : Triple X} (l : built L t u) (r : built L d v) :
    built L (t+d+3) (both u v) := by
  obtain ⟨P,p,pa,pb,pg⟩ := l
  obtain ⟨Q,s,qa,qb,qg⟩ := r
  obtain ⟨R,r,k,h⟩ := s.feed p id (fun w a => p.keep w a)
  have ra := Run.bin false r (k _ pa) (h _ qa)
  have rb := Run.bin false ra (.inl (k _ pb)) (.inl (h _ qb))
  have rg := Run.bin false rb (.inl (.inl (k _ pg))) (.inl (.inl (h _ qg)))
  exact ⟨_,rg,.inl (.inl (.inr rfl)),.inl (.inr rfl),.inr rfl⟩

def answer (u : Triple X) : Signal X := op false u.a (op true u.b (inv u.g))

theorem buildAnswer {u : Triple X} (e : built L t u) :
    ∃ K, Run L (t+2) 1 K ∧ K (answer u) := by
  obtain ⟨P,p,a,b',g⟩ := e
  have n := Run.neg p g
  have m' := Run.bin true n (.inl b') (.inr rfl)
  exact ⟨_,.bin false m' (.inl (.inl a)) (.inr rfl),.inr rfl⟩


/-- When a true meet and a high guard both lie below a tested join,
    the zero cofactor already accepts that join. -/
theorem collision (D : Data m b f) {p z w : Word m} (hp : f p) (hz : D.G z)
    (lp : le p w) (lz : le z w) : D.A w := by
  rcases (D.law w).mp (D.fInc _ _ lp hp) with yes | ⟨_,low⟩
  · exact yes
  · exact False.elim (low (D.gInc _ _ lz hz))

theorem rectangle (D : Data m b f) {I J : Type} (x : I → Word m) (y : J → Word m)
    (Z : Prop) (low : ∀ i j, D.G (meet (x i) (y j)) → Z)
    (high : Z → (∃ i, D.G (x i)) ∨ (∃ j, D.G (y j))) :
    (∃ i j, bit D (x i,y j)) ↔
      (∃ i j, D.A (joinW (x i) (y j))) ∨ ((∃ i j, D.B (meet (x i) (y j))) ∧ ¬Z) := by
  constructor
  · rintro ⟨i,j,a | a⟩
    · exact .inl ⟨i,j,a⟩
    · by_cases hz : Z
      · rcases high hz with ⟨k,g⟩ | ⟨k,g⟩
        · exact .inl ⟨k,j,collision D a g (fun _ e => .inr e.2) (fun _ => .inl)⟩
        · exact .inl ⟨i,k,collision D a g (fun _ e => .inl e.1) (fun _ => .inr)⟩
      · have ok := (D.law _).mp a
        exact .inr ⟨⟨i,j,ok.elim (D.under _) And.left⟩,hz⟩
  · rintro (⟨i,j,h⟩ | ⟨⟨i,j,h⟩,n⟩)
    · exact ⟨i,j,.inl h⟩
    · exact ⟨i,j,.inr ((D.law _).mpr (.inr ⟨h,fun g => n (low i j g)⟩))⟩

abbrev Grid (m : Nat) := (Bool → Word m) × (Bool → Word m)
def left (i : Bool) (v : Grid m) := v.1 i
def right (i : Bool) (v : Grid m) := v.2 i
def gridRaw (m : Nat) : Stock (Grid m) := fun w =>
  ∃ i a, raw m a ∧ (w = a ∘ left i ∨ w = a ∘ right i)
def grid (D : Data m b f) : Signal (Grid m) := fun z => ∃ i j, bit D (z.1 i,z.2 j)
def four (D : Data m b f) : Triple (Grid m) :=
  let E := fun i j => edge D (left i) (right j)
  both (both (E false false) (E false true)) (both (E true false) (E true true))

theorem cases4 (a : Bool → Bool → Prop) :
    (∃ i j, a i j) ↔ ((a false false ∨ a false true) ∨ (a true false ∨ a true true)) := by
  simp only [Bool.exists_bool]

theorem correct (D : Data m b f) : grid D = answer (four D) := by
  funext z
  apply propext
  have r := rectangle D z.1 z.2 (∃ i j, D.G (meet (z.1 i) (z.2 j)))
    (fun i j h => ⟨i,j,h⟩) (by
      rintro ⟨i,j,g⟩
      exact .inl ⟨i,D.gInc _ _ (fun _ e => e.1) g⟩)
  rw [cases4 (fun i j => D.G (meet (z.1 i) (z.2 j))),
      cases4 (fun i j => D.B (meet (z.1 i) (z.2 j))),
      cases4 (fun i j => D.A (joinW (z.1 i) (z.2 j)))] at r
  exact r

theorem buildGrid (D : Data m b f) :
    ∃ K, Run (gridRaw m) (8*m+8*b+11) 1 K ∧ K (grid D) := by
  have E (i j : Bool) : built (gridRaw m) (2*m+2*b) (edge D (left i) (right j)) :=
    buildEdge D (left i) (right j) (fun w h => ⟨i,w,h,.inl rfl⟩)
        (fun w h => ⟨j,w,h,.inr rfl⟩)
  have p := buildAnswer (buildBoth (buildBoth (E false false) (E false true))
    (buildBoth (E true false) (E true true)))
  rw [correct D]
  have e (u : Nat) (h : u = 2*m+2*b) :
      8*m+8*b+11 = (u+u+3)+(u+u+3)+3+2 := by omega
  rw [e _ rfl]
  exact p

/-- In this model an arbitrary positive redesign for the pair recovers the
    seed at the same cost. Grid and pair have four and two blocks respectively. -/
theorem fourCorners {M : Stock (Word m)} (p : Run (raw m) b 1 M)
    (ho : M f) (hf : inc le f) :
    ∃ D : Data m b f,
      inc (fun x y => le x.1 y.1 ∧ le x.2 y.2) (bit D) ∧
      (∃ K, Run (gridRaw m) (8*m+8*b+11) 1 K ∧ K (grid D)) ∧
      ∀ t q J, Run (pairRaw m) t q J → J (bit D) → ∃ K, Run (raw m) t q K ∧ K f := by
  obtain ⟨D⟩ := decompose p ho hf
  exact ⟨D,bitInc D,buildGrid D,fun _ _ _ => recover D⟩

#print axioms decompose
#print axioms diagonal
#print axioms bitInc
#print axioms recover
#print axioms rectangle
#print axioms buildGrid
#print axioms fourCorners


/- Use two extra copies of the seed guard instead of the four meet-guards.
   The sole negative input now depends only on the left blocks. -/
def firstTwo (L : Stock X) (k : Nat) (u : Triple X) :=
  ∃ K, Run L k 0 K ∧ K u.a ∧ K u.b

theorem ignoreThird {u : Triple X} (p : built L t u) : firstTwo L t u := by
  obtain ⟨K,k,a,b',_⟩ := p
  exact ⟨K,k,a,b'⟩

theorem mergeTwo {u v : Triple X} (l : firstTwo L t u) (r : firstTwo L d v) :
    firstTwo L (t+d+2) (both u v) := by
  obtain ⟨P,p,pa,pb⟩ := l
  obtain ⟨Q,s,qa,qb⟩ := r
  obtain ⟨R,r,k,h⟩ := s.feed p id (fun w a => p.keep w a)
  have ra := Run.bin false r (k _ pa) (h _ qa)
  have rb := Run.bin false ra (.inl (k _ pb)) (.inl (h _ qb))
  exact ⟨_,rb,.inl (.inr rfl),.inr rfl⟩

def leftGuard (D : Data m b f) : Signal (Grid m) :=
  op false (D.G ∘ left false) (D.G ∘ left true)

theorem leftCorrect (D : Data m b f) :
    grid D = answer ⟨(four D).a,(four D).b,leftGuard D⟩ := by
  funext z
  apply propext
  have r := rectangle D z.1 z.2 (∃ i, D.G (z.1 i))
    (fun i _ h => ⟨i,D.gInc _ _ (fun _ e => e.1) h⟩) Or.inl
  rw [cases4 (fun i j => D.B (meet (z.1 i) (z.2 j))),
      cases4 (fun i j => D.A (joinW (z.1 i) (z.2 j))),
      Bool.exists_bool (p := fun i => D.G (z.1 i))] at r
  exact r

theorem buildLeft (D : Data m b f) :
    ∃ P K, Run (gridRaw m) (8*m+10*b+7) 0 P ∧ P (leftGuard D) ∧
      Run (add P (inv (leftGuard D))) 2 0 K ∧ K (grid D) := by
  have E (i j : Bool) : firstTwo (gridRaw m) (2*m+2*b) (edge D (left i) (right j)) :=
    ignoreThird (buildEdge D (left i) (right j) (fun w h => ⟨i,w,h,.inl rfl⟩)
        (fun w h => ⟨j,w,h,.inr rfl⟩))
  have p := mergeTwo (mergeTwo (E false false) (E false true))
    (mergeTwo (E true false) (E true true))
  obtain ⟨Q,s,a,b'⟩ := p
  obtain ⟨_,g,hg,_⟩ := D.zero
  have lx (i : Bool) : inputs (gridRaw m) (left i) :=
    fun w h => ⟨i,w,h,.inl rfl⟩
  obtain ⟨P,r,k,h⟩ := g.feed s (left false) (fun w hw => s.keep _ (lx false w hw))
  obtain ⟨T,t',l,j⟩ := g.feed r (left true) (fun w hw => r.keep _ (lx true w hw))
  have u := Run.bin false t' (l _ (h _ hg)) (j _ hg)
  have e (v : Nat) (ht : v = 2*m+2*b) :
      8*m+10*b+7 = (v+v+2)+(v+v+2)+2+b+b+1 := by omega
  rw [e _ rfl,leftCorrect D]
  exact ⟨_,_,u,.inr rfl,.bin false (.bin true .input (.inl (.inl (l _ (k _ b'))))
    (.inr rfl)) (.inl (.inl (.inl (l _ (k _ a))))) (.inr rfl),.inr rfl⟩

#print axioms leftCorrect
#print axioms buildLeft

end Corners
