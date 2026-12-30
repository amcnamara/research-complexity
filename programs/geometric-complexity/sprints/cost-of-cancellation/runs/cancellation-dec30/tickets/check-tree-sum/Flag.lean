import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Sets
import Mathlib.Logic.Equiv.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
In each row, none is the output and some j is a nonnegative slack.
Other coordinates are held fixed. The affine equations have the same
right hand side at every point, including under arbitrary row swaps.
-/
namespace TreeFlag

variable {I T V : Type*} [LinearOrder I] [Fintype T] [AddCommGroup V] [Module ℝ V]

abbrev Table (I T : Type*) := I → Option T → ℝ

def valid (f : Table I T →ₗ[ℝ] V) (rhs : V) (x : Table I T) :=
  f x = rhs ∧ ∀ i j, 0 ≤ x i (some j)

def through (y : I → ℝ) (b : I) (x : Table I T) :=
  ∀ i ≤ b, x i none = y i

def move (x : Table I T) (a b : I) : Table I T := x ∘ Equiv.swap a b

def symmetric (f : Table I T →ₗ[ℝ] V) (rhs : V) :=
  ∀ x, valid f rhs x → ∀ i j, valid f rhs (move x i j)

variable {f : Table I T →ₗ[ℝ] V} {rhs : V} {a b c : I} {y : I → ℝ}

/-- Pick a point on the prefix face whose c row has every possible
positive slack. Every remaining row can be swapped into the c row. -/
theorem full (hs : symmetric f rhs) (bc : b < c)
    (base : ∃ x, valid f rhs x ∧ through y b x) :
    ∃ x, valid f rhs x ∧ through y b x ∧ ∀ z, valid f rhs z → through y b z →
      ∀ k, b < k → ∀ j, 0 < z k (some j) → 0 < x c (some j) := by
  classical
  let face := {x | valid f rhs x ∧ through y b x}
  let pos (x : Table I T) : Set T := {j | 0 < x c (some j)}
  obtain ⟨x, ⟨hx, tx⟩, hmax⟩ :=
    Set.Finite.exists_maximal_wrt' pos face (Set.toFinite _) base
  refine ⟨x, hx, tx, ?_⟩
  intro z hz tz k hk j hj
  let z' := move z c k
  have vz : valid f rhs z' := hs z hz c k
  have tz' : through y b z' := by
    intro i hi
    have hci := (hi.trans_lt bc).ne
    have hki := (hi.trans_lt hk).ne
    simpa [z', move, Equiv.swap_apply_of_ne_of_ne hci hki] using tz i hi
  let w := x + (2 : ℝ)⁻¹ • (z' - x)
  have vw : w ∈ face := by
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · simp only [w, map_add, map_smul, map_sub, hx.1, vz.1, sub_self, smul_zero, add_zero]
    · intro i l
      simp only [w, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
      linarith [hx.2 i l, vz.2 i l]
    · intro i hi
      simp [w, tx i hi, tz' i hi]
  have incl : pos x ⊆ pos w := by
    intro l hl
    change 0 < x c (some l) at hl
    change 0 < w c (some l)
    simp only [w, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
    linarith [vz.2 c l]
  have back : pos w ⊆ pos x := (hmax w vw incl).ge
  apply back
  have hpos : 0 < z' c (some j) := by simpa [z', move] using hj
  change 0 < w c (some j)
  simp only [w, Pi.add_apply, Pi.smul_apply, Pi.sub_apply, smul_eq_mul]
  linarith [hx.2 c j]

/-- Take a sufficiently small step, simultaneously in every slack. -/
theorem step (u v : T → ℝ) (nn : ∀ j, 0 ≤ v j)
    (h : ∀ j, 0 < u j → 0 < v j) :
    ∃ e : ℝ, 0 < e ∧ e ≤ 1 ∧ ∀ j, e * u j ≤ v j := by
  classical
  let scale (j : T) := if 0 < u j then v j / u j else 1
  let costs := insert (1 : ℝ) (Finset.univ.image scale)
  have ne : costs.Nonempty := ⟨1, Finset.mem_insert_self _ _⟩
  have he : 0 < costs.min' ne := by
    have hm := Finset.min'_mem costs ne
    rcases Finset.mem_insert.mp hm with he | he
    · rw [he]; exact one_pos
    obtain ⟨j, _, hj⟩ := Finset.mem_image.mp he
    rw [← hj]
    dsimp [scale]
    split
    · rename_i hu
      exact div_pos (h j hu) hu
    · exact one_pos
  refine ⟨costs.min' ne, he, Finset.min'_le _ _ (Finset.mem_insert_self _ _), ?_⟩
  · intro j
    have le : costs.min' ne ≤ scale j :=
      Finset.min'_le _ _ (Finset.mem_insert_of_mem (Finset.mem_image_of_mem _ (Finset.mem_univ j)))
    by_cases hu : 0 < u j
    · simp only [scale, if_pos hu] at le
      exact (le_div_iff₀ hu).mp le
    exact (mul_nonpos_of_nonneg_of_nonpos he.le (le_of_not_gt hu)).trans (nn j)

/-- A strictly ordered pair in a lexicographic optimum consumes a slack.
The point certifying it may depend on the pair. Every point of its prefix
face has that slack zero in every later row. -/
theorem consume (hs : symmetric f rhs) (ab : a < b) (bc : b < c)
    (base : ∃ x, valid f rhs x ∧ through y b x)
    (opt : ∀ z, valid f rhs z → (∀ i < b, z i none = y i) → z b none ≤ y b)
    (gap : y b < y a) :
    ∃ j, (∃ x, valid f rhs x ∧ through y b x ∧ 0 < x a (some j)) ∧
      ∀ z, valid f rhs z → through y b z → ∀ k, b < k → ¬ 0 < z k (some j) := by
  obtain ⟨x, hx, tx, live⟩ := full hs bc base
  by_cases stop : ∃ j, 0 < x a (some j) ∧ ¬ 0 < x c (some j)
  · obtain ⟨j, hj, hz⟩ := stop
    exact ⟨j, ⟨x, hx, tx, hj⟩, fun z h t k hk hk' => hz (live z h t k hk j hk')⟩
  have covers (j) (hj : 0 < x a (some j)) : 0 < x c (some j) :=
    by_contra fun hn => stop ⟨j, hj, hn⟩
  obtain ⟨e, he, he1, pay⟩ := step (fun j => x a (some j)) (fun j => x c (some j))
    (hx.2 c) covers
  let p := move x a b
  have hp : valid f rhs p := hs x hx a b
  let d := (p - x) - (move p b c - move x b c)
  let z := x + e • d
  have fix (i) (ib : i ≠ b) (ic : i ≠ c) : z i = x i := by
    simp [z, d, move, Equiv.swap_apply_of_ne_of_ne ib ic]
  have cb : Equiv.swap a b c = c :=
    Equiv.swap_apply_of_ne_of_ne (ab.trans bc).ne' bc.ne'
  have changeB (j) : z b j = x b j + e * (x a j - x b j) := by
    simp [z, d, p, move, cb]
  have changeC (j) : z c j = x c j - e * (x a j - x b j) := by
    simp [z, d, p, move, cb, sub_eq_add_neg]
    ring
  have good : valid f rhs z := by
    constructor
    · simp only [z, d, map_add, map_smul, map_sub, hx.1, hp.1,
        (hs x hx b c).1, (hs p hp b c).1, sub_self, smul_zero, add_zero]
    intro i j
    by_cases ib : i = b
    · subst i
      rw [changeB]
      have l := mul_nonneg (sub_nonneg.mpr he1) (hx.2 b j)
      have r := mul_nonneg he.le (hx.2 a j)
      linarith only [l, r]
    by_cases ic : i = c
    · subst i
      rw [changeC]
      linarith only [pay j, mul_nonneg he.le (hx.2 b j)]
    rw [fix i ib ic]
    exact hx.2 i j
  have old (i) (hi : i < b) : z i none = y i := by
    rw [fix i hi.ne (hi.trans bc).ne]
    exact tx i hi.le
  have bad := opt z good old
  rw [changeB, tx a ab.le, tx b le_rfl] at bad
  exact (not_le.mpr (lt_add_of_pos_right _ (mul_pos he (sub_pos.mpr gap))) bad).elim

/-- Count separated pairs. All equations, permutation feasibility,
lexicographic optimality, strict gaps and order conditions are explicit. -/
theorem flags {U : Type*} [LinearOrder U] [Fintype U] (a b c : U → I)
    (ab : ∀ u, a u < b u) (bc : ∀ u, b u < c u)
    (sep : ∀ u v, u < v → b u < a v)
    (hs : symmetric f rhs) (base : ∃ x, valid f rhs x ∧ ∀ i, x i none = y i)
    (opt : ∀ i z, valid f rhs z → (∀ k < i, z k none = y k) → z i none ≤ y i)
    (gap : ∀ u, y (b u) < y (a u)) :
    Fintype.card U ≤ Fintype.card T := by
  obtain ⟨x, hx, tx⟩ := base
  choose j has vanish using fun u => consume hs (ab u) (bc u)
    ⟨x, hx, fun i _ => tx i⟩ (opt (b u)) (gap u)
  have diff (u v) (h : u < v) : j u ≠ j v := by
    intro eq
    obtain ⟨z, hz, tz, pos⟩ := has v
    rw [← eq] at pos
    exact vanish u z hz (fun i hi => tz i (hi.trans ((sep u v h).trans (ab v)).le))
      (a v) (sep u v h) pos
  apply Fintype.card_le_of_injective j
  intro u v he
  rcases lt_trichotomy u v with lt | eq | gt
  · exact (diff u v lt he).elim
  · exact eq
  · exact (diff v u gt he.symm).elim

#print axioms full
#print axioms step
#print axioms consume
#print axioms flags
end TreeFlag
