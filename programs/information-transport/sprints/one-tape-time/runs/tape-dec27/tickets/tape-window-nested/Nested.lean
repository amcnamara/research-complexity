import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Field.ZMod
import Mathlib.Tactic.Ring
open Finset Polynomial

/-! Separation and paid traversal for the nested address schedule. -/
namespace WindowNested

variable {q D L k r : ℕ}

/-- Trial digits cover each residue at most twice. -/
theorem twoCopies (h : D ≤ 2*q) (s : Finset (Fin D)) (z : ZMod q) :
    #{i ∈ s | (i.val : ZMod q) = z} ≤ 2 := by
  let f := fun i : Fin D => decide (i.val < q)
  have tr : ∀ i : Fin D, (i.val : ZMod q) = z →
      i.val = z.val + (if f i then 0 else q) := by
    intro i e
    have a : i.val % q = z.val := by rw [← ZMod.val_natCast, e]
    have b := i.isLt
    by_cases hi : i.val < q
    · rw [Nat.mod_eq_of_lt hi] at a
      simpa [f, hi] using a
    · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at a
      simp [f, hi]
      omega
  suffices #{i ∈ s | (i.val : ZMod q) = z} ≤ #(univ : Finset Bool) by simpa using this
  apply card_le_card_of_injOn f (fun _ _ => mem_univ _)
  intro i hi j hj eq
  apply Fin.ext
  rw [tr i (mem_filter.mp hi).2, tr j (mem_filter.mp hj).2, eq]

variable [Fact q.Prime]

def hit (D : ℕ) (p u : (ZMod q)[X]) : Finset (Fin D) :=
  univ.filter fun i => p.eval (i.val : ZMod q) = u.eval (i.val : ZMod q)

theorem few (h : D ≤ 2*q) {p u : (ZMod q)[X]} (ne : p ≠ u)
    (hp : p.natDegree ≤ L) (hu : u.natDegree ≤ L) :
    #(hit D p u) ≤ 2*L := by
  let a := (p-u).roots
  have root : ∀ i ∈ hit D p u, (i.val : ZMod q) ∈ a.toFinset := by
    intro i hi
    rw [Multiset.mem_toFinset, mem_roots (sub_ne_zero.mpr ne), IsRoot, eval_sub]
    exact sub_eq_zero.mpr (mem_filter.mp hi).2
  have bound := card_le_mul_card_image_of_maps_to root 2 (fun z _ => twoCopies h _ z)
  exact bound.trans (Nat.mul_le_mul_left 2 (a.toFinset_card_le.trans
    ((card_roots' (p-u)).trans ((natDegree_sub_le p u).trans (max_le hp hu)))))

def box (k : ℕ) (s : Finset (Fin D)) : Finset (Fin k → Fin D) :=
  univ.filter fun t => ∀ j, t j ∈ s

theorem boxBound (s : Finset (Fin D)) : #(box k s) ≤ (#s)^k := by
  let f : ↥(box k s) → (Fin k → ↥s) := fun t j =>
    ⟨t.val j, (mem_filter.mp t.property).2 j⟩
  have inj : Function.Injective f := by
    intro t u eq
    exact Subtype.ext (funext fun j => congrArg Subtype.val (congrFun eq j))
  simpa only [Fintype.card_coe, Fintype.card_fun, Fintype.card_fin]
    using Fintype.card_le_of_injective f inj

/-- One trial distinguishes the target simultaneously from all references. -/
theorem separate {p : (ZMod q)[X]} (A : Finset (ZMod q)[X]) (h : D ≤ 2*q)
    (hp : p.natDegree ≤ L) (hu : ∀ u ∈ A, u.natDegree ≤ L)
    (out : p ∉ A) (cap : #A ≤ r) (room : r*(2*L)^k < D^k) :
    ∃ t : Fin k → Fin D, ∀ u ∈ A, ∃ j,
      p.eval ((t j).val : ZMod q) ≠ u.eval ((t j).val : ZMod q) := by
  classical
  let bad := fun u => box k (hit D p u)
  have b : ∀ u ∈ A, #(bad u) ≤ (2*L)^k := by
    intro u a
    have ne : p ≠ u := fun eq => out (eq.symm ▸ a)
    exact (boxBound _).trans (Nat.pow_le_pow_left (few h ne hp (hu u a)) k)
  have lt := lt_of_le_of_lt ((card_biUnion_le_card_mul A bad _ b).trans
    (Nat.mul_le_mul_right _ cap)) room
  by_contra! fail
  have all : univ ⊆ A.biUnion bad := by
    intro t _
    obtain ⟨u, hu', eq⟩ := fail t
    exact mem_biUnion.mpr ⟨u, hu', mem_filter.mpr ⟨mem_univ _, fun j =>
      mem_filter.mpr ⟨mem_univ _, eq j⟩⟩⟩
  apply Nat.not_le_of_lt lt
  simpa only [card_univ, Fintype.card_fun, Fintype.card_fin] using card_le_card all

#print axioms separate
/-- Count only changes between trials of a complete subtree.
The endpoints are charged once at the outermost level. -/
def links (D : ℕ) : ℕ → ℕ
  | 0 => 0
  | k+1 => D * links D k + (D-1)*D^(k+1)

theorem internal (D k : ℕ) : links D k = k * (D-1) * D^k := by
  induction k with
  | zero => simp [links]
  | succ k ih =>
    rw [links, ih, pow_succ]
    ring

theorem charged (D k : ℕ) : D^k + links D k + D^k = (2+k*(D-1))*D^k := by
  rw [internal]
  ring

/-- Packing the low bits preserves a common block bound when
the two block sizes are comparable by divisibility. -/
theorem packed {x y R H : ℕ} (hp : 0 < H) (rp : 0 < R)
    (align : R ≤ H ∨ H ∣ R) (same : x / H = y / H) :
    x % R < y % R + min R H := by
  by_cases le : R ≤ H
  · rw [min_eq_left le]
    have := Nat.mod_lt x rp
    omega
  obtain ⟨j, e⟩ := align.resolve_left le
  rw [min_eq_right (by omega), e, Nat.mod_mul, Nat.mod_mul, same]
  have := Nat.mod_lt x hp
  omega

#print axioms packed

#print axioms charged
end WindowNested
