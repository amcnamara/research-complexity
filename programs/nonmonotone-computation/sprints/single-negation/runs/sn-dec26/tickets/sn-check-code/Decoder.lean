import Cross

/- Application of the pinned Cross.lean to the independent ports of (6).
   A profile records actual weights of disjoint groups of ports. -/

open TotalCode
namespace PortCheck
variable {I : Type}

structure Profile (I : Type) where
  raw : Nat
  ones : Nat
  zeros : Nat
  block : I → Nat

def increases (x y : Profile I) :=
  x.raw ≤ y.raw ∧ x.ones ≤ y.ones ∧ x.zeros ≤ y.zeros ∧ ∀ i, x.block i ≤ y.block i

def valid (n o : Nat) (x : Profile I) :=
  x.raw ≤ n ∧ x.ones ≤ o ∧ ∀ i, x.block i ≤ n+1

def mass (l : List I) (x : Profile I) := (l.map x.block).sum

theorem massMono (l : List I) {x y : Profile I} (h : increases x y) :
    mass l x ≤ mass l y := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons i l ih =>
    simp only [mass, List.map_cons, List.sum_cons] at *
    exact Nat.add_le_add (h.2.2.2 i) ih

theorem massLo (l : List I) (x : Profile I) (q : Nat) (z : Word I)
    (full : ∀ i, z i → q ≤ x.block i) : q * size l z ≤ mass l x := by
  classical
  induction l with
  | nil => simp [mass, size]
  | cons i l ih =>
    simp only [mass, size, List.filter_cons, List.map_cons, List.sum_cons] at *
    by_cases h : z i
    · have := full i h
      simp only [h, decide_true, if_true, List.length_cons, Nat.mul_succ]
      omega
    · simp [h]
      omega

theorem massHi (l : List I) (x : Profile I) (q : Nat) (z : Word I)
    (bound : ∀ i, x.block i ≤ q) (nz : ∀ i, 0 < x.block i → z i) :
    mass l x ≤ q * size l z := by
  classical
  induction l with
  | nil => simp [mass, size]
  | cons i l ih =>
    simp only [mass, size, List.filter_cons, List.map_cons, List.sum_cons] at *
    by_cases h : z i
    · have := bound i
      simp only [h, decide_true, if_true, List.length_cons, Nat.mul_succ]
      omega
    · have := mt (nz i) h
      simp [h]
      omega

-- There are o designated ones. The feature threshold is t+1.
variable (l : List I) (n o t : Nat)

def majority (x : Profile I) :=
  o + (n+1)*(t+1) ≤ x.raw + x.ones + x.zeros + mass l x

def decode (x : Profile I) : Word I := fun i =>
  (o ≤ x.ones ∧ n+1 ≤ x.block i) ∨
    (majority l n o t x ∧ (0 < x.zeros ∨ 0 < x.block i))

theorem layout (m : Nat) (ok : t < m) :
    let r := (n+1)*m + n
    let pad := r - (n+1)*(t+1)
    pad + (n+1)*(t+1) = r ∧ n + (n+1)*m + pad + (n+1)*(t+1) = 2*r := by
  have := Nat.mul_le_mul_left (n+1) (show t+1 ≤ m from ok)
  dsimp
  omega

theorem mono {x y : Profile I} (h : increases x y) :
    sub (decode l n o t x) (decode l n o t y) := by
  intro i hit
  have more := massMono l h
  obtain ⟨raw,ones,zeros,blocks⟩ := h
  have := blocks i
  unfold decode majority at *
  omega

theorem threshold (enough : t < l.length) (x : Profile I) (ok : valid n o x) :
    majority l n o t x ↔ t < size l (decode l n o t x) := by
  have head := ok.1
  have pad := ok.2.1
  constructor
  · intro high
    by_cases spill : 0 < x.zeros
    · have all : sub (bar (fun _ => False)) (decode l n o t x) :=
        fun _ _ => .inr ⟨high,.inl spill⟩
      have full := complement l (fun _ => False)
      rw [emptySize, Nat.zero_add] at full
      have many := subSize l all
      rw [full] at many
      exact Nat.lt_of_lt_of_le enough many
    · have ub := massHi l x (n+1) (decode l n o t x) ok.2.2
        (fun _ h => .inr ⟨high,.inr h⟩)
      refine Nat.lt_of_not_ge (fun small => ?_)
      have := Nat.mul_le_mul_left (n+1) small
      unfold majority at high
      rw [Nat.mul_succ] at high
      omega
  · intro many
    apply Classical.byContradiction
    intro low
    have full (i) (on : decode l n o t x i) := on.resolve_right (fun h => low h.1)
    have good : o ≤ x.ones := by
      apply Classical.byContradiction
      intro fail
      have empty : decode l n o t x = (fun _ => False) := by
        funext i
        exact propext ⟨fun h => fail (full i h).1, False.elim⟩
      rw [empty,emptySize] at many
      omega
    have lb := massLo l x (n+1) (decode l n o t x) (fun i h => (full i h).2)
    have := Nat.mul_le_mul_left (n+1) (show t+1 ≤ size l (decode l n o t x) from many)
    unfold majority at low
    omega

open Classical in
noncomputable def code (raw : Nat) (z : Word I) : Profile I :=
  ⟨raw,o,0,fun i => if z i then n+1 else 0⟩

theorem recover (raw : Nat) (z : Word I) :
    decode l n o t (code n o raw z) = z := by
  classical
  funext i
  by_cases h : z i <;> simp [decode,code,h]

theorem bounded (raw : Nat) (z : Word I) (bound : raw ≤ n) :
    valid n o (code n o raw z) := by
  refine ⟨bound,Nat.le_refl _,fun i => ?_⟩
  by_cases h : z i <;> simp [code,h]

variable (u v : Gate I) (a b h k : Nat)

noncomputable def outer (x : Profile I) :=
  let z := decode l n o (a+h) x
  let A := ¬prune l v b k (bar z)
  let B := A ∨ prune l u a h z
  A ∨ (B ∧ ¬majority l n o (a+h) x)

theorem compose (gap : l.length = a+b+1+(h+k))
    (x : Profile I) (ok : valid n o x) :
    outer l n o u v a b h k x ↔ switched l u a v b h k (decode l n o (a+h) x) := by
  have cut := threshold l n o (a+h) (by omega) x ok
  unfold outer switched
  simp only [cut, Nat.not_lt]
  exact ⟨fun hit => hit.elim Or.inl (fun hh => hh.1.elim Or.inl
    (fun left => .inr ⟨left,hh.2⟩)),
    fun hit => hit.elim Or.inl (fun hh => .inr ⟨.inr hh.1,hh.2⟩)⟩

theorem total (hu : mon u) (hv : mon v) (gap : l.length = a+b+1+(h+k))
    (cross : intersecting l u a v b) (x y : Profile I)
    (ox : valid n o x) (oy : valid n o y) (xy : increases x y) :
    outer l n o u v a b h k x → outer l n o u v a b h k y := by
  rw [compose l n o u v a b h k gap x ox,compose l n o u v a b h k gap y oy]
  exact increasing l u a v b hu hv h k gap cross (mono l n o _ xy)

theorem correct (hu : mon u) (hv : mon v) (gap : l.length = a+b+1+(h+k))
    (cross : intersecting l u a v b) (raw : Nat) (bound : raw ≤ n)
    (z : Word I) (f : Prop) (yes : f → short l u a z)
    (no : ¬f → short l v b (bar z)) :
    outer l n o u v a b h k (code n o raw z) ↔ f := by
  rw [compose l n o u v a b h k gap _ (bounded n o raw z bound), recover]
  exact exactAnswer l u a v b hu hv h k gap cross z f yes no

#print axioms layout
#print axioms mono
#print axioms threshold
#print axioms recover
#print axioms compose
#print axioms total
#print axioms correct

end PortCheck
