import Std

namespace PowerMatching

/-- Rank data of a finite tuple list. No element need exist when size is zero. -/
structure Ranks (X : Type) where
  size : Nat
  pos : X → Nat
  bound : ∀ x, pos x < size
  onto : ∀ i, i < size → ∃ x, pos x = i

variable {X Y Z O : Type}

namespace Ranks

variable (L : Ranks X)

def First (x : X) := ∀ y, L.pos x ≤ L.pos y
def Last (x : X) := ∀ y, L.pos y ≤ L.pos x
def Next (x y : X) :=
  L.pos x < L.pos y ∧ ∀ z, L.pos x < L.pos z → L.pos y ≤ L.pos z

theorem first (x : X) : L.First x ↔ L.pos x = 0 := by
  constructor
  · intro h
    obtain ⟨y,hy⟩ := L.onto 0 (Nat.lt_of_le_of_lt (Nat.zero_le _) (L.bound x))
    have := h y
    omega
  · intro e y
    omega

theorem last (x : X) : L.Last x ↔ L.pos x + 1 = L.size := by
  have := L.bound x
  constructor
  · intro h
    obtain ⟨y,hy⟩ := L.onto (L.size-1) (by omega)
    have := h y
    omega
  · intro e y
    have := L.bound y
    omega

theorem nextRank (x y : X) : L.Next x y ↔ L.pos y = L.pos x + 1 := by
  constructor
  · rintro ⟨lt, near⟩
    have := L.bound y
    obtain ⟨z,hz⟩ := L.onto (L.pos x + 1) (by omega)
    have := near z (by omega)
    omega
  · intro e
    exact ⟨by omega, fun _ _ => by omega⟩

end Ranks

/-- Least closure with a first pair and simultaneous successor steps. -/
inductive Pair (L : Ranks X) (R : Ranks Y) : X → Y → Prop
  | seed {x y} (left : L.First x) (right : R.First y) : Pair L R x y
  | step {x y u v} (prev : Pair L R x y) (l : L.Next x u) (r : R.Next y v) :
      Pair L R u v

theorem equalRank (L : Ranks X) (R : Ranks Y) (x : X) (y : Y) :
    Pair L R x y ↔ L.pos x = R.pos y := by
  constructor
  · intro h
    induction h with
    | seed a b => exact ((L.first _).mp a).trans ((R.first _).mp b).symm
    | step _ a b ih =>
      rw [L.nextRank] at a
      rw [R.nextRank] at b
      omega
  · suffices allRanks : ∀ i, ∀ u v, L.pos u = i → R.pos v = i → Pair L R u v from
      fun eq => allRanks _ x y rfl eq.symm
    intro i
    induction i with
    | zero =>
      intro u v hu hv
      exact .seed ((L.first _).mpr hu) ((R.first _).mpr hv)
    | succ i ih =>
      intro u v hu hv
      have := L.bound u
      have := R.bound v
      obtain ⟨x',hx⟩ := L.onto i (by omega)
      obtain ⟨y',hy⟩ := R.onto i (by omega)
      exact .step (ih x' y' hx hy) ((L.nextRank _ _).mpr (by omega))
        ((R.nextRank _ _).mpr (by omega))

def enough (L : Ranks X) (R : Ranks Y) := ∃ x y, L.Last x ∧ Pair L R x y

theorem compareSizes (L : Ranks X) (R : Ranks Y) :
    enough L R ↔ 0 < L.size ∧ L.size ≤ R.size := by
  constructor
  · rintro ⟨x,y,last,hit⟩
    rw [L.last] at last
    rw [equalRank] at hit
    have := R.bound y
    omega
  · rintro ⟨pos,le⟩
    obtain ⟨x,hx⟩ := L.onto (L.size-1) (by omega)
    obtain ⟨y,hy⟩ := R.onto (L.size-1) (by omega)
    exact ⟨x,y,(L.last x).mpr (by omega),(equalRank _ _ _ _).mpr (hx.trans hy.symm)⟩

/-- For a single graph, O indexes its auxiliary orders. The tuple ranks
    vary with the order, but the three sizes are fixed. -/
def output (L : O → Ranks X) (A : O → Ranks Y) (B : O → Ranks Z)
    (firstYes : O → Prop) (o : O) :=
  enough (L o) (A o) ∧ enough (L o) (B o) ∧ firstYes o

theorem disagreement (L : O → Ranks X) (A : O → Ranks Y) (B : O → Ranks Z)
    (firstYes : O → Prop) (n b a d : Nat) (pos : 0 < n) (hd : 0 < d)
    (total : ∀ o, (L o).size = n^a)
    (yes : ∀ o, (A o).size = b^d)
    (no : ∀ o, (B o).size = (n-b)^d)
    (startYes : 0 < b → ∃ o, firstYes o)
    (startNo : 0 < n-b → ∃ o, ¬firstYes o) :
    (∃ i j, output L A B firstYes i ∧ ¬output L A B firstYes j) ↔
      n^a ≤ b^d ∧ n^a ≤ (n-b)^d := by
  have pk : 0 < n^a := Nat.pow_pos pos
  simp only [output, compareSizes, total, yes, no, pk, true_and]
  constructor
  · rintro ⟨_,_,⟨ha,hb,_⟩,_⟩
    exact ⟨ha,hb⟩
  · rintro ⟨ha,hb⟩
    have nonempty (k : Nat) (h : n^a ≤ k^d) : 0 < k := by
      by_cases e : k = 0
      · rw [e, Nat.zero_pow hd] at h
        omega
      omega
    obtain ⟨i,hi⟩ := startYes (nonempty _ ha)
    obtain ⟨j,hj⟩ := startNo (nonempty _ hb)
    exact ⟨i,j,⟨ha,hb,hi⟩,fun bad => hj bad.2.2⟩

#print axioms equalRank
#print axioms compareSizes
#print axioms disagreement
end PowerMatching
