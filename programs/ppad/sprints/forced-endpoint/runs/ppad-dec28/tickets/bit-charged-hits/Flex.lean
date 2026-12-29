import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Module.NatInt

namespace MovableRoots
open Finset

section Counts
variable {I : Type}

/-- If the ratio of unread positions is at least 1/j, one whole
layer has at least this ratio. The numbers may differ by layer. -/
theorem layer (s : Finset I) (nonempty : s.Nonempty) (u slots : I → ℕ)
    (j : ℕ) (total : ∑ i ∈ s, slots i ≤ (∑ i ∈ s, u i)*j) :
    ∃ i ∈ s, slots i ≤ u i*j := by
  by_contra! h
  rw [Finset.sum_mul] at total
  exact (not_lt_of_ge total) (Finset.sum_lt_sum_of_nonempty nonempty h)

/-- Every root in one layer has the same number of positions. -/
theorem roots (width j r free unread : ℕ) (pos : 0 < width)
    (density : r*width ≤ unread*j) (support : unread ≤ free*width) :
    r ≤ free*j := by
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    _ ≤ _ := density
    _ ≤ _ := Nat.mul_le_mul_right _ support
    _ = _ := by ring

/-- The union of light groups contributes at most half the lower
bound on the total number of free bits. Also used inside a group. -/
theorem groups [DecidableEq I] (s : Finset I) (u : I → ℕ) (w j : ℕ) (pos : 0 < w)
    (cap : ∀ i ∈ s, u i ≤ w)
    (dense : s.card*w ≤ (∑ i ∈ s, u i)*j) :
    s.card ≤ (s.filter (fun i => w ≤ u i * (2*j))).card * (2*j) := by
  let g := s.filter (fun i => w ≤ u i * (2*j))
  have all (i : I) (hi : i ∈ s) :
      u i * (2*j) ≤ w + (if i ∈ g then w*(2*j) else 0) := by
    by_cases h : i ∈ g
    · rw [if_pos h]
      exact (Nat.mul_le_mul_right _ (cap _ hi)).trans (Nat.le_add_left _ _)
    · have lt : u i * (2*j) < w := by
        by_contra! bad
        exact h (mem_filter.mpr ⟨hi, bad⟩)
      rw [if_neg h]
      omega
  have h := sum_le_sum all
  have he : s.filter (fun i => i ∈ g) = g :=
    by rw [filter_mem_eq_inter, inter_eq_right.mpr (show g ⊆ s from filter_subset _ _)]
  rw [← sum_mul, sum_add_distrib, ← sum_filter, he, sum_const, sum_const] at h
  simp only [smul_eq_mul, Nat.cast_id] at h
  change s.card ≤ g.card*(2*j)
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [show (∑ i ∈ s, u i)*(2*j) = 2*((∑ i ∈ s, u i)*j) by ring,
      show g.card*(w*(2*j)) = g.card*(2*j)*w by ring] at h
  omega

/-- The residue of a Hamming weight over at least d free positions
can be set to any value modulo d. -/
theorem weight (s : Finset I) (d fixed target : ℕ)
    (enough : d ≤ s.card) (bound : target < d) :
    ∃ a ⊆ s, (fixed+a.card) % d = target := by
  let k := target+d-fixed%d
  have low := Nat.mod_lt fixed (show 0 < d by omega)
  have small := Nat.mod_lt k (show 0 < d by omega)
  obtain ⟨a, ha, eq⟩ := exists_subset_card_eq (s := s)
    (show k % d ≤ s.card by omega)
  refine ⟨a, ha, ?_⟩
  rw [eq, Nat.add_mod, Nat.mod_mod, Nat.add_mod_mod,
      show fixed%d+k = target+d by unfold k; omega, Nat.add_mod_right, Nat.mod_eq_of_lt bound]

end Counts
section Projection

/- At fixed geometric control, the next observed position is determined
by the previous bits. We grant the entire good-group symbol on each read.
Asking for it again costs a step but adds no coordinate to the view. -/
variable {I V R : Type} [DecidableEq I]

inductive Tree (I V R : Type) : ℕ → Type where
  | out : R → Tree I V R 0
  | read {n : ℕ} : I → (V → Tree I V R n) → Tree I V R (n+1)

namespace Tree

def run (x : I → V) : {p : ℕ} → Tree I V R p → R
  | _, out r => r
  | _, read i children => run x (children (x i))

def view (x : I → V) : {p : ℕ} → Tree I V R p → Finset I
  | _, out _ => ∅
  | _, read i children => insert i (view x (children (x i)))

variable {p : ℕ}

theorem size (x : I → V) (T : Tree I V R p) : (view x T).card ≤ p := by
  induction T with
  | out => simp [view]
  | read i children ih =>
    rw [view]
    exact (card_insert_le _ _).trans (Nat.succ_le_succ (ih (x i)))

theorem replay (x y : I → V) (T : Tree I V R p)
    (same : ∀ i ∈ view x T, y i = x i) :
    view y T = view x T ∧ run y T = run x T := by
  induction T with
  | out => exact ⟨rfl, rfl⟩
  | read i children ih =>
    rw [view] at same
    have h := same i (mem_insert_self _ _)
    have sub := ih (x i) (fun j hj => same j (mem_insert_of_mem hj))
    simp only [view, run, h, sub.1, sub.2, and_self]

/-- Every path event, even with a changing set of inspected indices,
has exactly its old cardinality after changing the required output
of the encoder. The supplied per-view bijection must fix read symbols. -/
theorem transport {D E : Type} (left : D → I → V) (right : E → I → V)
    (T : Tree I V R p) (accept : R → Prop)
    (link : Finset I → D ≃ E)
    (keep : ∀ S : Finset I, S.card ≤ p → ∀ d i, i ∈ S → right (link S d) i = left d i) :
    Nonempty ({d : D // accept (run (left d) T)} ≃
              {e : E // accept (run (right e) T)}) := by
  let f (d : D) := link (view (left d) T) d
  let g (e : E) := (link (view (right e) T)).symm e
  have hf (d : D) := replay (left d) (right (f d)) T
    (keep _ (size _ T) d)
  have hg (e : E) : view (left (g e)) T = view (right e) T ∧
      run (left (g e)) T = run (right e) T := by
    apply replay
    intro i hi
    have h := keep _ (size (right e) T) (g e) i hi
    unfold g at *
    rw [Equiv.apply_symm_apply] at h
    exact h.symm
  refine ⟨{
    toFun := fun d => ⟨f d.val, by rw [(hf d.val).2]; exact d.property⟩
    invFun := fun e => ⟨g e.val, by rw [(hg e.val).2]; exact e.property⟩
    left_inv := ?_
    right_inv := ?_
  }⟩
  · intro d
    apply Subtype.ext
    change g (f d.val) = d.val
    have eq := (hf d.val).1
    unfold g
    rw [eq]
    exact Equiv.symm_apply_apply _ _
  · intro e
    apply Subtype.ext
    change f (g e.val) = e.val
    have eq := (hg e.val).1
    unfold f
    rw [eq]
    exact Equiv.apply_symm_apply _ _

end Tree
end Projection

#print axioms layer
#print axioms roots
#print axioms groups
#print axioms weight
#print axioms Tree.size
#print axioms Tree.replay
#print axioms Tree.transport

end MovableRoots
