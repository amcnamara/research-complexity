import Std

/-!
A wire is named by its Boolean function on the current domain. A bank records
the functions available from raw wires and earlier gates. Each step adds one
AND, OR or NOT gate, regardless of repeated uses or coincident functions.
Use the coordinate projections and constants as the initial bank on a cube.
-/
namespace OneDeletion

abbrev Wire (X : Type) := X → Bool
abbrev Bank (X : Type) := Wire X → Prop
variable {X Y : Type} {S T P : Bank X} {s q t j k : Nat} {f : Wire X}

def add (S : Bank X) (a : Wire X) : Bank X := fun w => S w ∨ w = a
def bin (b : Bool) (a c : Wire X) : Wire X :=
  fun x => if b then a x && c x else a x || c x
def inv (g : Wire X) : Wire X := fun x => !(g x)

inductive Run : Bank X → Nat → Nat → Bank X → Prop
  | done {S} : Run S 0 0 S
  | pos {S T s q a c} (b : Bool) : S a → S c →
      Run (add S (bin b a c)) s q T → Run S (s+1) q T
  | neg {S T s q g} : S g →
      Run (add S (inv g)) s q T → Run S (s+1) (q+1) T

def Has (S : Bank X) (s q : Nat) (f : Wire X) := ∃ T, Run S s q T ∧ T f

theorem Run.keep (d : Run S s q T) (w : Wire X) (h : S w) : T w := by
  induction d with
  | done => exact h
  | pos _ _ _ _ ih | neg _ _ ih => exact ih (.inl h)

theorem Run.le (d : Run S s q T) : q ≤ s := by
  induction d <;> omega

theorem Run.thenHas (d : Run S s q T) (e : Has T t j f) :
    Has S (s+t) (q+j) f := by
  obtain ⟨U, r, out⟩ := e
  refine ⟨U, ?_, out⟩
  clear out
  induction d with
  | done => simpa using r
  | pos b a c _ ih =>
    rw [Nat.succ_add]
    exact .pos b a c (ih r)
  | neg g _ ih =>
    rw [Nat.succ_add, Nat.succ_add]
    exact .neg g (ih r)

/-- Split after the kth NOT. Only the upper bound on the prefix size
is needed, so any split with the correct counts suffices. -/
theorem Run.split (d : Run S s q T) (hk : k ≤ q) :
    ∃ (m : Nat) (U : Bank X), m ≤ s ∧ Run S m k U ∧ Run U (s-m) (q-k) T := by
  induction d generalizing k with
  | done =>
    have : k = 0 := by omega
    subst k
    exact ⟨0, _, by omega, .done, .done⟩
  | pos b a c _ ih =>
    obtain ⟨m,U,hm,r,l⟩ := ih hk
    exact ⟨m+1,U,by omega,.pos b a c r, by simpa using l⟩
  | neg g l ih =>
    cases k with
    | zero => exact ⟨0,_,by omega,.done,by simpa using Run.neg g l⟩
    | succ k =>
      obtain ⟨m,U,hm,r,l⟩ := ih (Nat.le_of_succ_le_succ hk)
      exact ⟨m+1,U,by omega,.neg g r,by simpa using l⟩

/-- Ordinary substitution into an arbitrary receiver. -/
theorem Has.subst (d : Has S s q f) (u : Y → X) {V : Bank Y}
    (avail : ∀ w, S w → V (w ∘ u)) : Has V s q (f ∘ u) := by
  obtain ⟨T,r,out⟩ := d
  induction r generalizing V with
  | done => exact ⟨_,.done,avail _ out⟩
  | @pos _ _ _ _ l r b a c _ ih =>
    obtain ⟨U,l,yes⟩ := ih (V := add V (bin b (l ∘ u) (r ∘ u))) (by
      rintro w (h|rfl)
      · exact .inl (avail w h)
      · exact .inr rfl) out
    exact ⟨U,.pos b (avail _ a) (avail _ c) l,yes⟩
  | @neg _ _ _ _ w g _ ih =>
    obtain ⟨U,l,yes⟩ := ih (V := add V (inv (w ∘ u))) (by
      rintro w (h|rfl)
      · exact .inl (avail w h)
      · exact .inr rfl) out
    exact ⟨U,.neg (avail _ g) l,yes⟩

def Covers (u : X → Y) (S : Bank X) (V : Bank Y) :=
  ∀ w, S w → ∃ v, V v ∧ v ∘ u = w

/-- Replacing a wire by a fresh input only specifies its old value on
the image of u. Rebuild the program, with freedom off this image. -/
theorem Run.extend (d : Run S s q T) {u : X → Y} {V : Bank Y}
    (av : Covers u S V) : ∃ U, Run V s q U ∧ Covers u T U := by
  induction d generalizing V with
  | done => exact ⟨_,.done,av⟩
  | pos b a c _ ih =>
    obtain ⟨a',ha,rfl⟩ := av _ a
    obtain ⟨c',hc,rfl⟩ := av _ c
    obtain ⟨U,l,h⟩ := ih (V := add V (bin b a' c')) (by
      rintro w (hw|rfl)
      · obtain ⟨v,hv,eq⟩ := av w hw
        exact ⟨v,.inl hv,eq⟩
      · exact ⟨_,.inr rfl,rfl⟩)
    exact ⟨U,.pos b ha hc l,h⟩
  | neg g _ ih =>
    obtain ⟨g',hg,rfl⟩ := av _ g
    obtain ⟨U,l,h⟩ := ih (V := add V (inv g')) (by
      rintro w (hw|rfl)
      · obtain ⟨v,hv,eq⟩ := av w hw
        exact ⟨v,.inl hv,eq⟩
      · exact ⟨_,.inr rfl,rfl⟩)
    exact ⟨U,.neg hg l,h⟩

def maj (a b c : Wire X) := bin false (bin true a b) (bin true (bin false a b) c)

theorem Has.majority (d : Has S s q f) {a b : Wire X} (ha : S a) (hb : S b) :
    Has S (s+4) q (maj a b f) := by
  obtain ⟨T,r,out⟩ := d
  have x := r.keep _ ha
  have y := r.keep _ hb
  apply r.thenHas (t := 4) (j := 0)
  refine ⟨_,.pos true x y (.pos false (.inl x) (.inl y)
    (.pos true (.inr rfl) (.inl (.inl out))
    (.pos false (.inl (.inl (.inr rfl))) (.inr rfl) .done))), .inr rfl⟩

def Up (R : X → X → Prop) (w : Wire X) := ∀ x y, R x y → w x ≤ w y
def Positive (R : X → X → Prop) (S : Bank X) := ∀ w, S w → Up R w
def extra (R : X → X → Prop) (x y : X × Bool) := R x.1 y.1 ∧ x.2 ≤ y.2
def free (S : Bank X) : Bank (X × Bool) :=
  fun w => w = Prod.snd ∨ ∃ a, S a ∧ w = a ∘ Prod.fst

theorem pos_free {R : X → X → Prop} (ok : Positive R S) :
    Positive (extra R) (free S) := by
  rintro _ (rfl|⟨a,ha,rfl⟩) x y h
  · exact h.2
  · exact ok _ ha _ _ h.1

theorem pos_add {R : X → X → Prop} (ok : Positive R S) (b : Bool)
    {a c : Wire X} (ha : S a) (hc : S c) : Positive R (add S (bin b a c)) := by
  rintro w (hw|rfl)
  · exact ok w hw
  intro x y xy
  have A := ok _ ha _ _ xy
  have C := ok _ hc _ _ xy
  unfold bin
  revert A C
  cases a x <;> cases c x <;> cases a y <;> cases c y <;> cases b <;> decide

def sectionAt (g : Wire X) (x : X) := (x, !(g x))

/-- The continuation h is arbitrary off the true section. -/
theorem repair {R : X → X → Prop} {g : Wire X} {h : Wire (X × Bool)}
    (hg : Up R g) (hf : Up R f) (eq : h ∘ sectionAt g = f) :
    Up (extra R) (maj (g ∘ Prod.fst) Prod.snd h) ∧
    maj (g ∘ Prod.fst) Prod.snd h ∘ sectionAt g = f := by
  have fixed : maj (g ∘ Prod.fst) Prod.snd h =
      maj (g ∘ Prod.fst) Prod.snd (f ∘ Prod.fst) := by
    funext ⟨x,z⟩
    have e : h (x, !(g x)) = f x := congrFun eq x
    cases he : g x <;> cases z <;> simp [he, maj, bin] at e ⊢ <;> assumption
  rw [fixed]
  constructor
  · intro x y xy
    have a := hg _ _ xy.1
    have b := xy.2
    have c := hf _ _ xy.1
    simp only [maj, bin, Function.comp_apply]
    revert a b c
    cases g x.1 <;> cases g y.1 <;> cases x.2 <;> cases y.2 <;>
      cases f x.1 <;> cases f y.1 <;> decide
  · funext x
    simp only [Function.comp_apply, sectionAt, maj, bin]
    cases g x <;> cases f x <;> rfl

/-- Adjoin k raw coordinates, one at a time. -/
def Space : Nat → Type → Type
  | 0, X => X
  | k+1, X => Space k (X × Bool)

def Inputs : (k : Nat) → {X : Type} → Bank X → Bank (Space k X)
  | 0, _, S => S
  | k+1, _, S => Inputs k (free S)

def Order : (k : Nat) → {X : Type} → (X → X → Prop) →
    Space k X → Space k X → Prop
  | 0, _, R => R
  | k+1, _, R => Order k (extra R)

theorem inputs_pos (k : Nat) {a c : Wire X} (b : Bool) (ha : S a) (hc : S c) :
    ∃ A C, Inputs k S A ∧ Inputs k S C ∧
      Inputs k (add S (bin b a c)) = add (Inputs k S) (bin b A C) := by
  induction k generalizing X with
  | zero => exact ⟨a,c,ha,hc,rfl⟩
  | succ k ih =>
    have h : free (add S (bin b a c)) =
        add (free S) (bin b (a ∘ Prod.fst) (c ∘ Prod.fst)) := by
      funext w
      apply propext
      constructor
      · rintro (h|⟨v,(hv|rfl),rfl⟩)
        · exact .inl (.inl h)
        · exact .inl (.inr ⟨_,hv,rfl⟩)
        · exact .inr rfl
      · rintro ((h|⟨v,hv,rfl⟩)|rfl)
        · exact .inl h
        · exact .inr ⟨_,.inl hv,rfl⟩
        · exact .inr ⟨_,.inr rfl,rfl⟩
    simp only [Inputs,h]
    exact ih (S := free S) (.inr ⟨a,ha,rfl⟩) (.inr ⟨c,hc,rfl⟩)

/-- A prefix of p gates with k NOTs can be retained on the way back.
The comparison graph can have ANY redesign, with j NOTs at cost t. -/
theorem openPrefix {p : Nat} {R : X → X → Prop} (r : Run S p k P)
    (ok : Positive R S) (d : Has P s q f) (inc : Up R f) :
    ∃ H : Wire (Space k X), Up (Order k R) H ∧
      Has (Inputs k S) (p+s+3*k) q H ∧
      ∀ t j, Has (Inputs k S) t j H → Has S (p+t) (k+j) f := by
  induction p generalizing X s k with
  | zero =>
    cases r
    exact ⟨f,inc,by simpa [Inputs] using d,fun t j h => by simpa [Inputs] using h⟩
  | succ p ih =>
    cases r with
    | @pos _ _ _ _ a c b ha hc tail =>
      obtain ⟨H,up,new,back⟩ := ih tail (pos_add ok b ha hc) d inc
      obtain ⟨A,C,hA,hC,eq⟩ := inputs_pos k b ha hc
      rw [eq] at new back
      refine ⟨H,up,?_,?_⟩
      · rw [show p+1+s+3*k = (p+s+3*k)+1 by omega]
        obtain ⟨V,l,y⟩ := new
        exact ⟨V,.pos b hA hC l,y⟩
      · intro t j h
        have h' := h.subst id (V := add (Inputs k S) (bin b A C)) (fun _ hx => .inl hx)
        obtain ⟨V,l,y⟩ := back t j h'
        rw [Nat.succ_add]
        exact ⟨V,.pos b ha hc l,y⟩
    | @neg _ _ _ k g hg tail =>
      have av : Covers (sectionAt g) (add S (inv g)) (free S) := by
        rintro w (hw|rfl)
        · exact ⟨_,.inr ⟨w,hw,rfl⟩,rfl⟩
        · exact ⟨_,.inl rfl,rfl⟩
      obtain ⟨V,l,cv⟩ := tail.extend av
      obtain ⟨U,u,out⟩ := d
      obtain ⟨W,w,cw⟩ := u.extend cv
      obtain ⟨v,hv,eq⟩ := cw _ out
      have dv : Has V s q v := ⟨W,w,hv⟩
      have h₁ : V (g ∘ Prod.fst) := l.keep _ (.inr ⟨g,hg,rfl⟩)
      have h₂ : V Prod.snd := l.keep _ (.inl rfl)
      obtain ⟨mon,tie⟩ := repair (ok g hg) inc eq
      obtain ⟨H,up,new,back⟩ := ih l (pos_free ok) (dv.majority h₁ h₂) mon
      refine ⟨H,up,?_,?_⟩
      · rw [show p+1+s+3*(k+1) = p+(s+4)+3*k by omega]
        exact new
      · intro t j h
        have plug := (back t j h).subst (sectionAt g) (V := add S (inv g)) (by
          rintro _ (rfl|⟨a,ha,rfl⟩)
          · exact .inr rfl
          · exact .inl ha)
        rw [tie] at plug
        obtain ⟨Z,z,out⟩ := plug
        rw [Nat.succ_add, Nat.succ_add]
        exact ⟨Z,.neg hg z,out⟩

theorem reduction {R : X → X → Prop} (ok : Positive R S)
    (d : Has S s (k+q) f) (inc : Up R f) :
    ∃ H : Wire (Space k X), Up (Order k R) H ∧ Has (Inputs k S) (s+3*k) q H ∧
      ∃ p, p+q ≤ s ∧ ∀ t j, Has (Inputs k S) t j H → Has S (p+t) (k+j) f := by
  obtain ⟨T,r,out⟩ := d
  obtain ⟨p,V,hp,first,last⟩ := r.split (show k ≤ k+q by omega)
  rw [show k+q-k = q by omega] at last
  obtain ⟨H,up,new,back⟩ := openPrefix first ok ⟨T,last,out⟩ inc
  rw [Nat.add_sub_of_le hp] at new
  exact ⟨H,up,new,p,by have := last.le; omega,back⟩

#print axioms repair
#print axioms openPrefix
#print axioms reduction

/-- Coordinate wires and free constants on a raw Boolean cube. -/
def raw (n : Nat) : Bank (Fin n → Bool) :=
  fun w => (∃ i, w = fun x => x i) ∨ (∃ b, w = fun _ => b)

def below (n : Nat) (x y : Fin n → Bool) := ∀ i, x i ≤ y i

theorem raw_positive (n : Nat) : Positive (below n) (raw n) := by
  rintro _ (⟨i,rfl⟩|⟨b,rfl⟩) x y h
  · exact h i
  · change b ≤ b
    cases b <;> decide

/-- The auxiliary comparison function is increasing on n+k independent bits.
The output of *any* positive rewrite is available on the original n bits
with k NOTs and fewer than s+t gates if the rewrite cost t. -/
theorem oneNot {n : Nat} {a : Wire (Fin n → Bool)}
    (src : Has (raw n) s (k+1) a) (inc : Up (below n) a) :
    ∃ H : Wire (Space k (Fin n → Bool)), Up (Order k (below n)) H ∧
      Has (Inputs k (raw n)) (s+3*k) 1 H ∧
      ∀ t, Has (Inputs k (raw n)) t 0 H →
        ∃ u, u < s+t ∧ Has (raw n) u k a := by
  obtain ⟨H,up,price,p,hp,back⟩ := reduction (k := k) (q := 1) (raw_positive n) src inc
  exact ⟨H,up,price,fun t h => ⟨p+t,by omega,back t 0 h⟩⟩

#print axioms oneNot

end OneDeletion
