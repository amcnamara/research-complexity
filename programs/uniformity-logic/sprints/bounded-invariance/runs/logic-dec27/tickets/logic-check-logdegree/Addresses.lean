import Mathlib.Data.Fintype.Card

/-!
Each new digit is prepended, so index zero is the most recently
attached selector. Every possible parent path contributes a reading.
No assumption of a unique parent or a chosen spanning tree.
-/
namespace Addresses
variable {X L : Type}

structure Data (X L : Type) where
  level : Nat → X → Prop
  kids : Nat → X → Finset X
  signal : X → L → Prop

variable (D : Data X L)

def read (n : Nat) (x : X) : Nat → L → Prop
  | 0, a => D.signal x a
  | i+1, a => ∃ p, D.level (n-1) p ∧ x ∈ D.kids (n-1) p ∧ read (n-1) p i a

def spells : List L → X → Prop
  | [], x => D.level 0 x
  | a::w, x => D.level (w.length + 1) x ∧ D.signal x a ∧
      ∃ p, spells w p ∧ x ∈ D.kids w.length p

structure Checks [Fintype L] (h : Nat) : Prop where
  base : ∃! x, D.level 0 x
  typed : ∀ n, n < h → ∀ p, D.level n p → ∀ x ∈ D.kids n p, D.level (n+1) x
  parent : ∀ n, n < h → ∀ x, D.level (n+1) x → ∃ p, D.level n p ∧ x ∈ D.kids n p
  digit : ∀ n, n < h → ∀ x, D.level (n+1) x → ∃ a, D.signal x a
  cover : ∀ n, n < h → ∀ p, D.level n p → ∀ a, ∃ x ∈ D.kids n p, D.signal x a
  cap : ∀ n, n < h → ∀ p, D.level n p → (D.kids n p).card ≤ Fintype.card L
  exclude : ∀ n, n ≤ h → ∀ x, D.level n x → ∀ i, i < n →
    ∀ a, read D n x i a → ¬ ∃ b, b ≠ a ∧ read D n x i b

variable {D} {h n : Nat} {x p : X} {u v : List L}

theorem depth (s : spells D u x) : D.level u.length x := by
  cases u with
  | nil => exact s
  | cons => exact s.1

theorem trace (s : spells D u x) (i : Nat) (hi : i < u.length) :
    read D u.length x i u[i] := by
  induction u generalizing x i with
  | nil => simp at hi
  | cons a w ih =>
    obtain ⟨_, sig, p, pre, edge⟩ := s
    cases i with
    | zero => exact sig
    | succ i => exact ⟨p, depth pre, edge, ih pre i (Nat.lt_of_succ_lt_succ hi)⟩

variable [Fintype L] (c : Checks D h)
include c

theorem agree (hn : n ≤ h) (hx : D.level n x) (i : Nat) (hi : i < n) {a b : L}
    (ha : read D n x i a) (hb : read D n x i b) : a = b := by
  by_contra ne
  exact c.exclude n hn x hx i hi a ha ⟨b, Ne.symm ne, hb⟩

theorem uniqueAddress (hu : u.length ≤ h) (same : u.length = v.length)
    (a : spells D u x) (b : spells D v x) : u = v := by
  apply List.ext_getElem same
  intro i iu iv
  exact agree c hu (depth a) i iu (trace a i iu) (by rw [same]; exact trace b i iv)

theorem oneChild (lt : n < h) (hp : D.level n p) (a : L) :
    ∃! x, x ∈ D.kids n p ∧ D.signal x a := by
  classical
  have pick (b : L) : ∃ z : ↥(D.kids n p), D.signal z.val b := by
    obtain ⟨y, hy, s⟩ := c.cover n lt p hp b
    exact ⟨⟨y, hy⟩, s⟩
  let f := fun b => (pick b).choose
  have sig (b : L) : D.signal (f b).val b := (pick b).choose_spec
  have unique (b : L) {z : X} (hz : z ∈ D.kids n p)
      (s : D.signal z b) (d : L) (t : D.signal z d) : b = d :=
    agree c lt (c.typed n lt p hp z hz) 0 (Nat.zero_lt_succ _) s t
  have inj : Function.Injective f := by
    intro b d eq
    exact unique b (f b).property (sig b) d (by rw [eq]; exact sig d)
  have onto : Function.Surjective f := by
    by_contra fail
    have large := Fintype.card_lt_of_injective_not_surjective f inj fail
    rw [Fintype.card_coe] at large
    exact Nat.not_le_of_gt large (c.cap n lt p hp)
  refine ⟨(f a).val, ⟨(f a).property, sig a⟩, ?_⟩
  rintro z ⟨hz, s⟩
  obtain ⟨b, eq⟩ := onto ⟨z, hz⟩
  have ba : b = a := unique b hz (by simpa [eq] using sig b) a s
  exact (congrArg Subtype.val (ba ▸ eq : f a = ⟨z, hz⟩)).symm

theorem existsAddress (le : n ≤ h) (hx : D.level n x) :
    ∃ w : List L, w.length = n ∧ spells D w x := by
  induction n generalizing x with
  | zero => exact ⟨[], rfl, hx⟩
  | succ n ih =>
    obtain ⟨a, ha⟩ := c.digit n le x hx
    obtain ⟨y, hy, e⟩ := c.parent n le x hx
    obtain ⟨w, rfl, pre⟩ := ih (by omega) hy
    exact ⟨a::w, rfl, hx, ha, y, pre, e⟩

theorem oneVertex (short : u.length ≤ h) : ∃! x, spells D u x := by
  induction u with
  | nil => exact c.base
  | cons a w ih =>
    have lt : w.length < h := short
    obtain ⟨y, hy, fixed⟩ := ih lt.le
    obtain ⟨z, ⟨edge, sig⟩, only⟩ := oneChild c lt (depth hy) a
    refine ⟨z, ⟨c.typed _ lt y (depth hy) z edge, sig, y, hy, edge⟩, ?_⟩
    rintro v ⟨_, d, y', hy', e⟩
    rw [fixed y' hy'] at e
    exact only v ⟨e, d⟩

-- A second incoming edge at a different parent would produce two
-- address traces at a common child. Both prefixes must already coincide.
theorem oneParent (lt : n < h) (hx : D.level (n+1) x) :
    ∃! p, D.level n p ∧ x ∈ D.kids n p := by
  obtain ⟨p, hp, ep⟩ := c.parent n lt x hx
  obtain ⟨u, hu, su⟩ := existsAddress c lt.le hp
  obtain ⟨a, ha⟩ := c.digit n lt x hx
  refine ⟨p, ⟨hp, ep⟩, ?_⟩
  rintro y ⟨hy, ey⟩
  obtain ⟨v, hv, sv⟩ := existsAddress c lt.le hy
  have left : spells D (a::u) x :=
    ⟨by rw [hu]; exact hx, ha, p, su, by rw [hu]; exact ep⟩
  have right : spells D (a::v) x :=
    ⟨by rw [hv]; exact hx, ha, y, sv, by rw [hv]; exact ey⟩
  have same := uniqueAddress c (by simpa [hu] using lt) (by simp [hu, hv]) left right
  have uv := (List.cons.inj same).2
  subst v
  exact (oneVertex c (by omega : u.length ≤ h)).unique sv su

#print axioms uniqueAddress
#print axioms oneChild
#print axioms existsAddress
#print axioms oneVertex
#print axioms oneParent
end Addresses
