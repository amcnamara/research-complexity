import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- A uniformly random permutation assigns each label to a position.
   T is the set of leading positions, S the compulsory labels.
   Counts are unnormalized sums of indicators. -/
namespace TournamentPlacement
open Finset Equiv

variable {V : Type*} [DecidableEq V] [Fintype V]

noncomputable def hits (T S : Finset V) (σ : Perm V) : ℝ :=
  if ∀ a ∈ S, σ a ∈ T then 1 else 0

lemma swap_hits (T S : Finset V) {a b : V} (ha : a ∉ S) (hb : b ∉ S)
    (σ : Perm V) : hits T S (σ * swap a b) = hits T S σ := by
  unfold hits
  have h : ∀ x ∈ S, (σ * swap a b) x = σ x := by
    intro x hx
    rw [Perm.mul_apply, swap_apply_of_ne_of_ne]
    · intro e; exact ha (e ▸ hx)
    · intro e; exact hb (e ▸ hx)
  have same : (∀ x ∈ S, (σ * swap a b) x ∈ T) ↔ ∀ x ∈ S, σ x ∈ T :=
    ⟨fun h' x hx => (h x hx) ▸ h' x hx, fun h' x hx => (h x hx).symm ▸ h' x hx⟩
  simp only [same]

lemma extend (T S : Finset V) (a : V) (σ : Perm V) :
    hits T (insert a S) σ = hits T S σ * (if σ a ∈ T then 1 else 0) := by
  unfold hits
  by_cases h : σ a ∈ T <;> simp [Finset.forall_mem_insert, h]

lemma least (T S : Finset V) {a : V} (ha : a ∉ S) (b : V) :
    ∑ σ : Perm V, hits T (insert a S) σ ≤ ∑ σ : Perm V, hits T (insert b S) σ := by
  by_cases hb : b ∈ S
  · rw [insert_eq_of_mem hb]
    refine sum_le_sum fun σ _ => ?_
    rw [extend]
    unfold hits
    split_ifs <;> norm_num
  · rw [← Equiv.sum_comp (Equiv.mulRight (swap a b)) (hits T (insert a S))]
    apply le_of_eq
    refine sum_congr rfl fun σ _ => ?_
    change hits T (insert a S) (σ * swap a b) = _
    rw [extend, extend, swap_hits T S ha hb, Perm.mul_apply, swap_apply_left]

lemma average_next (T S : Finset V) {a : V} (ha : a ∉ S) :
    (Fintype.card V : ℝ) * (∑ σ : Perm V, hits T (insert a S) σ) ≤
      T.card * (∑ σ : Perm V, hits T S σ) := by
  calc
    _ = ∑ _b : V, ∑ σ : Perm V, hits T (insert a S) σ := by simp
    _ ≤ ∑ b : V, ∑ σ : Perm V, hits T (insert b S) σ :=
      sum_le_sum fun b _ => least T S ha b
    _ = _ := by
      rw [sum_comm, mul_sum]
      refine sum_congr rfl fun σ _ => ?_
      simp only [extend, ← mul_sum]
      have hc : (∑ b : V, if σ b ∈ T then (1 : ℝ) else 0) = T.card := by
        rw [Equiv.sum_comp σ (fun b => if b ∈ T then (1 : ℝ) else 0)]
        simp [sum_boole, filter_mem_eq_inter]
      rw [hc, mul_comm]

theorem inclusion (T S : Finset V) {p : ℝ} (hp : 0 ≤ p)
    (rate : (T.card : ℝ) = Fintype.card V * p) (pos : 0 < Fintype.card V) :
    (∑ σ : Perm V, hits T S σ) ≤ p ^ S.card * Fintype.card (Perm V) := by
  induction S using Finset.induction_on with
  | empty => simp [hits]
  | @insert a S ha ih =>
    apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr pos : (0:ℝ) < Fintype.card V)
    refine le_trans (average_next T S ha) ?_
    rw [rate, card_insert_of_not_mem ha, pow_succ]
    calc
      _ ≤ (Fintype.card V * p) * (p ^ S.card * Fintype.card (Perm V)) :=
        mul_le_mul_of_nonneg_left ih (by positivity)
      _ = _ := by ring

/-- The ordered pairs avoid the compulsory labels and each other. -/
def separate (S : Finset V) : List (V × V) → Prop
  | [] => True
  | (a,b) :: es => a ≠ b ∧ a ∉ S ∧ b ∉ S ∧
      (∀ e ∈ es, e.1 ≠ a ∧ e.1 ≠ b ∧ e.2 ≠ a ∧ e.2 ≠ b) ∧ separate S es

noncomputable def agrees (rank : V → ℕ) (es : List (V × V)) (σ : Perm V) : ℝ :=
  if ∀ e ∈ es, rank (σ e.1) < rank (σ e.2) then 1 else 0

omit [Fintype V] in
lemma swap_agrees (rank : V → ℕ) (es : List (V × V)) {a b : V}
    (h : ∀ e ∈ es, e.1 ≠ a ∧ e.1 ≠ b ∧ e.2 ≠ a ∧ e.2 ≠ b)
    (σ : Perm V) : agrees rank es (σ * swap a b) = agrees rank es σ := by
  have same : (∀ e ∈ es, rank ((σ * swap a b) e.1) < rank ((σ * swap a b) e.2)) ↔
      ∀ e ∈ es, rank (σ e.1) < rank (σ e.2) := by
    have eq : ∀ e ∈ es, (σ * swap a b) e.1 = σ e.1 ∧ (σ * swap a b) e.2 = σ e.2 := by
      intro e he
      obtain ⟨ha,hb,hc,hd⟩ := h e he
      simp only [Perm.mul_apply, swap_apply_of_ne_of_ne ha hb, swap_apply_of_ne_of_ne hc hd,
        and_self]
    constructor <;> intro hh e he
    · simpa only [(eq e he).1, (eq e he).2] using hh e he
    · rw [(eq e he).1, (eq e he).2]
      exact hh e he
  simp only [agrees, same]

lemma first_pair (rank : V → ℕ) (es : List (V × V)) (a b : V) (σ : Perm V) :
    agrees rank ((a,b) :: es) σ =
      (if rank (σ a) < rank (σ b) then 1 else 0) * agrees rank es σ := by
  unfold agrees
  by_cases h : rank (σ a) < rank (σ b) <;> simp [List.forall_mem_cons, h]

/-- Doubling once per pair removes all the prescribed directions from the count. -/
theorem orientations (T S : Finset V) (rank : V → ℕ) (inj : Function.Injective rank)
    (es : List (V × V)) (dis : separate S es) :
    2 ^ es.length * (∑ σ : Perm V, hits T S σ * agrees rank es σ) =
      ∑ σ : Perm V, hits T S σ := by
  induction es with
  | nil => simp [agrees]
  | cons e es ih =>
    obtain ⟨a,b⟩ := e
    obtain ⟨hne,ha,hb,ht,hs⟩ := dis
    let f := fun σ : Perm V => hits T S σ * agrees rank ((a,b) :: es) σ
    have pair : ∀ σ : Perm V, f σ + f (σ * swap a b) = hits T S σ * agrees rank es σ := by
      intro σ
      simp only [f, first_pair, swap_hits T S ha hb, swap_agrees rank es ht, Perm.mul_apply,
        swap_apply_left, swap_apply_right]
      rcases lt_or_gt_of_ne ((inj.comp σ.injective).ne hne) with h | h
      · change rank (σ a) < rank (σ b) at h
        simp [h, not_lt_of_ge h.le]
      · change rank (σ b) < rank (σ a) at h
        simp [h, not_lt_of_ge h.le]
    have doubled : 2 * (∑ σ, f σ) = ∑ σ : Perm V, hits T S σ * agrees rank es σ := by
      calc
        _ = (∑ σ, f σ) + ∑ σ, f (σ * swap a b) := by
          rw [two_mul]
          exact congrArg ((∑ σ, f σ) + ·) (Equiv.sum_comp (Equiv.mulRight (swap a b)) f).symm
        _ = _ := by rw [← sum_add_distrib]; exact sum_congr rfl fun σ _ => pair σ
    rw [List.length_cons, pow_succ, mul_assoc, ← ih hs]
    exact congrArg ((2:ℝ) ^ es.length * ·) doubled

/-- The joint placement estimate, for any subevent of the two requirements.
    The pairs are only required to have the prescribed relative ranks. -/
theorem joint (T S : Finset V) (rank : V → ℕ) (inj : Function.Injective rank)
    (es : List (V × V)) (dis : separate S es) {p : ℝ} (hp : 0 ≤ p)
    (rate : (T.card : ℝ) = Fintype.card V * p) (pos : 0 < Fintype.card V)
    (event : Perm V → ℝ)
    (necessary : ∀ σ, event σ ≤ hits T S σ * agrees rank es σ) :
    2 ^ es.length * (∑ σ, event σ) ≤ p ^ S.card * Fintype.card (Perm V) := by
  calc
    _ ≤ 2 ^ es.length * (∑ σ, hits T S σ * agrees rank es σ) :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun σ _ => necessary σ) (by positivity)
    _ = _ := orientations T S rank inj es dis
    _ ≤ _ := inclusion T S hp rate pos

#print axioms inclusion
#print axioms orientations
#print axioms joint
end TournamentPlacement
