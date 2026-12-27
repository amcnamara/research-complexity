import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic

open Finset Polynomial

namespace PrivateWindow

/-- A frame contains both the original input and the full choice string.
Rows are tagged scans, columns the permanent physical bits. The row and
column conditions are consequences of the respective reference rules
along actual visits. Injectivity of the tag string is only on donors. -/
theorem sampled_closure {Frame Row Col Supply : Type} (first : Row)
    (data : Frame → Col → Bool) (code : Frame → Row → Bool)
    (path : Supply → Frame) (r : Supply) (a : Frame)
    (lossless : Function.Injective data) (distinct : Function.Injective (code ∘ path))
    (d : Row → Col → Supply)
    (reads : ∀ i j, data (path (d i j)) j = data a j)
    (tags : ∀ i j, code (path (d i j)) i = code a i)
    (row : ∀ i, code a i ≠ code (path r) i → ∃ s, ∀ j, d i j = s)
    (col : ∀ j, data a j ≠ data (path r) j → ∃ s, ∀ i, d i j = s) :
    ∃ s, path s = a := by
  by_cases e : code a = code (path r)
  · refine ⟨r, lossless ?_⟩
    funext j
    by_contra hj
    obtain ⟨s, hs⟩ := col j (Ne.symm hj)
    have eq : s = r := by
      apply distinct
      funext i
      have h := tags i j
      rw [hs, e] at h
      exact h
    have t := reads first j
    rw [hs, eq] at t
    exact hj t
  · obtain ⟨i, hi⟩ : ∃ i, code a i ≠ code (path r) i := by
      by_contra! h
      exact e (funext h)
    obtain ⟨s, hs⟩ := row i hi
    refine ⟨s, lossless ?_⟩
    funext j
    have h := reads i j
    rw [hs] at h
    exact h

/-- Count ordered seed PAIRS producing the same point-and-value record.
The map taking a colliding pair to its common point is injective. -/
theorem collision_count {K Seed : Type} [Field K]
    (embed : Seed → K) (hinj : Function.Injective embed)
    (p q : K[X]) (hne : p ≠ q)
    (pairs : Finset (Seed × Seed))
    (collide : ∀ w ∈ pairs, (w.1, p.eval (embed w.1)) = (w.2, q.eval (embed w.2))) :
    pairs.card ≤ max p.natDegree q.natDegree := by
  classical
  have point (w) (hw : w ∈ pairs) : w.1 = w.2 :=
    (Prod.mk.inj (collide w hw)).1
  calc
    pairs.card ≤ (p - q).roots.toFinset.card := by
      apply card_le_card_of_injOn (fun w => embed w.1)
      · intro w hw
        rw [Multiset.mem_toFinset, mem_roots (sub_ne_zero.mpr hne)]
        change eval (embed w.1) (p - q) = 0
        rw [eval_sub, sub_eq_zero]
        have hv := (Prod.mk.inj (collide w hw)).2
        rw [← point w hw] at hv
        exact hv
      · intro w hw v hv h
        have hfst : w.1 = v.1 := hinj h
        exact Prod.ext hfst ((point w hw).symm.trans (hfst.trans (point v hv)))
    _ ≤ (p - q).roots.card := Multiset.toFinset_card_le _
    _ ≤ (p - q).natDegree := card_roots' _
    _ ≤ _ := natDegree_sub_le p q

#print axioms sampled_closure
#print axioms collision_count


/-- Each view can be either side of any selected splice.
Both sides for each index must distinguish ALL words chosen. -/
theorem simultaneous {α ι β : Type} (pool : Finset α) (views : Finset ι)
    (proj : ι → α → β) [DecidableEq β] (hv : views.Nonempty) (L : ℕ) (hl : 0 < L)
    (fib : ∀ i ∈ views, ∀ x ∈ pool,
      (pool.filter fun y => proj i y = proj i x).card ≤ L)
    (m : ℕ) (room : m * (views.card * L) ≤ pool.card) :
    ∃ y ⊆ pool, y.card = m ∧ ∀ i ∈ views, Set.InjOn (proj i) ↑y := by
  classical
  induction m with
  | zero => exact ⟨∅, empty_subset _, rfl, by simp⟩
  | succ m ih =>
    have lt := Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self m)
      (Nat.mul_pos (card_pos.mpr hv) hl)
    obtain ⟨y, hy, cy, inj⟩ := ih (le_trans lt.le room)
    let bad (x : α) := views.biUnion (fun i => pool.filter fun z => proj i z = proj i x)
    have bound : (y.biUnion bad).card < pool.card := calc
      _ ≤ y.card * (views.card * L) := by
        apply card_biUnion_le_card_mul
        exact fun x hx => card_biUnion_le_card_mul _ _ _ (fun i hi => fib i hi x (hy hx))
      _ < pool.card := by rw [cy]; exact lt_of_lt_of_le lt room
    obtain ⟨z, hz, fresh⟩ := not_subset.mp (show ¬pool ⊆ y.biUnion bad from
      fun h => (not_le.mpr bound) (card_le_card h))
    have diff (i) (hi : i ∈ views) (x) (hx : x ∈ y) : proj i z ≠ proj i x := by
      intro e
      exact fresh (mem_biUnion.mpr ⟨x, hx,
        mem_biUnion.mpr ⟨i, hi, mem_filter.mpr ⟨hz, e⟩⟩⟩)
    obtain ⟨i₀, hi₀⟩ := hv
    have out : z ∉ y := fun h => diff i₀ hi₀ z h rfl
    refine ⟨insert z y, insert_subset hz hy, by rw [card_insert_of_not_mem out, cy], ?_⟩
    intro i hi x hx w hw e
    rcases mem_insert.mp hx with ex | hx' <;> rcases mem_insert.mp hw with ew | hw'
    · exact ex.trans ew.symm
    · rw [ex] at e
      exact (diff i hi w hw' e).elim
    · rw [ew] at e
      exact (diff i hi x hx' e.symm).elim
    · exact inj i hi hx' hw' e

/-- A hybrid agreeing with different chosen words on the two
projections cannot be any chosen word, even a third one. -/
theorem absent {α β γ : Type} {y : Set α} (left : α → β) (right : α → γ)
    (l : Set.InjOn left y) (r : Set.InjOn right y)
    {x w z : α} (hx : x ∈ y) (hw : w ∈ y) (diff : x ≠ w)
    (a : left z = left x) (b : right z = right w) : z ∉ y :=
  fun hz => diff ((l hz hx a).symm.trans (r hz hw b))

#print axioms simultaneous
#print axioms absent


/-- If E[X] = μ and E[X²] ≤ μ + μ² + 2 μ z with z² ≤ 2 μ,
then an event containing the support of X has probability at least
μ / (2 + 3 μ). Use sums over equally likely draws, before normalization. -/
theorem failure_mass {Ω : Type} (draws : Finset Ω) (X event : Ω → ℝ)
    (μ z n : ℝ) (pos : 0 < μ) (hn : 0 < n)
    (support : ∀ w ∈ draws, event w = 1 ∨ (event w = 0 ∧ X w = 0))
    (mean : ∑ w ∈ draws, X w = n * μ)
    (second : ∑ w ∈ draws, X w ^ 2 ≤ n * (μ + μ ^ 2 + 2 * μ * z))
    (overlap : z ^ 2 ≤ 2 * μ) :
    n * μ ≤ (2 + 3 * μ) * ∑ w ∈ draws, event w := by
  let c := 2 + 3 * μ
  have cp : 0 < c := by dsimp [c]; linarith
  have zle : 2 * z ≤ 1 + 2 * μ := by nlinarith [sq_nonneg (z - 1)]
  have e2 : ∑ w ∈ draws, X w ^ 2 ≤ n * (c * μ) := by
    apply le_trans second
    apply mul_le_mul_of_nonneg_left _ hn.le
    dsimp [c]
    nlinarith [mul_le_mul_of_nonneg_left zle pos.le]
  have cert : ∑ w ∈ draws, 2 * c * X w ≤
      ∑ w ∈ draws, (X w ^ 2 + c ^ 2 * event w) := by
    apply sum_le_sum
    intro w hw
    rcases support w hw with he | ⟨he, hx⟩
    · rw [he]
      nlinarith [sq_nonneg (X w - c)]
    · simp [he, hx]
  rw [← mul_sum, mean, sum_add_distrib, ← mul_sum] at cert
  apply (mul_le_mul_left cp).mp
  change c * (n * μ) ≤ c * (c * ∑ w ∈ draws, event w)
  nlinarith

#print axioms failure_mass

end PrivateWindow
