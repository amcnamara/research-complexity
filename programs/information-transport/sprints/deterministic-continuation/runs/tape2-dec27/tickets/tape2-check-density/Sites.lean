import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

/-!
The post-marker tape walk is indexed by actual unit moves. Source and
destination determine direction. Each crossing also carries both states.
Edge e has endpoints e-1 and e.
-/
namespace MatchedSites
open Finset

structure Move where
  src : ℤ
  dst : ℤ
  before : ℕ
  after : ℕ

def walk (head : ℤ) : List Move → Prop
  | [] => True
  | m :: ms => m.src = head ∧ (m.dst = head - 1 ∨ m.dst = head + 1) ∧ walk m.dst ms

def across (e : ℤ) (m : Move) : Bool :=
  decide ((m.src = e - 1 ∧ m.dst = e) ∨ (m.src = e ∧ m.dst = e - 1))

def leaves (s : ℤ) (m : Move) := decide (m.src = s)

def hot (u : ℕ) (ms : List Move) (s : ℤ) : Prop :=
  u ≤ (ms.filter (across s)).length ∧ u ≤ (ms.filter (across (s+1))).length

/-- In the exterior of a cropped tile, a changed but unpaid cell has
    to be one of the two fringe cells. The two low edges may coincide. -/
theorem fringe {lo hi first last s : ℤ} (hits : ℤ → ℕ) (u : ℕ)
    (inside : lo ≤ s ∧ s < hi)
    (bounds : ∀ e, lo ≤ e → e ≤ hi → hits e < u → first ≤ e ∧ e ≤ last)
    (outside : s < first ∨ last ≤ s)
    (unpaid : hits s < u ∨ hits (s+1) < u) :
    s = first - 1 ∨ s = last := by
  rcases unpaid with low | low
  · have := bounds s inside.1 (by omega) low
    omega
  · have := bounds (s+1) (by omega) inside.2 low
    omega

private theorem balance (s head : ℤ) (ms : List Move) (ok : walk head ms) :
    (ms.filter (across s)).length + (ms.filter (across (s+1))).length +
    (if head = s then 1 else 0) ≤ 2 * (ms.filter (leaves s)).length + 1 := by
  induction ms generalizing head with
  | nil => simp; split <;> decide
  | cons m ms ih =>
    obtain ⟨rfl, step, rest⟩ := ok
    have tail := ih _ rest
    simp only [List.filter_cons, across, leaves, decide_eq_true_eq] at *
    split_ifs at * <;> (try simp only [List.length_cons]) <;> omega

/-- No unit move is charged at two departure sites. -/
theorem singleCharge (S : Finset ℤ) (ms : List Move) :
    ∑ s ∈ S, (ms.filter (leaves s)).length ≤ ms.length := by
  induction ms with
  | nil => simp
  | cons m ms ih =>
    have add (s : ℤ) : ((m :: ms).filter (leaves s)).length =
        (ms.filter (leaves s)).length + (if s = m.src then 1 else 0) := by
      by_cases h : s = m.src
      · simp [leaves, h]
      · simp [leaves, Ne.symm h, h]
    have one : ∑ s ∈ S, (if s = m.src then 1 else 0 : ℕ) ≤ 1 := by
      by_cases h : m.src ∈ S
      · rw [sum_eq_single_of_mem m.src h (fun _ _ ne => if_neg ne)]
        simp
      · rw [sum_eq_zero (fun s hs => if_neg (show s ≠ m.src from
            fun eq => h (eq ▸ hs)))]
        decide
    simp only [add, sum_add_distrib, List.length_cons]
    exact Nat.add_le_add ih one

theorem bill (S : Finset ℤ) (u : ℕ) (ms : List Move)
    (paid : ∀ s ∈ S, u ≤ (ms.filter (leaves s)).length) :
    S.card * u ≤ ms.length := by
  calc
    _ = ∑ _s ∈ S, u := by rw [sum_const, Nat.nsmul_eq_mul]
    _ ≤ _ := Nat.le_trans (sum_le_sum paid) (singleCharge S ms)

/-- Equality on the retained departure sites implies equality of
    a filtered sublist. This retains direction, order and both states. -/
theorem localize {xs ys : List Move} {fixed keep : Move → Bool}
    (same : xs.filter fixed = ys.filter fixed)
    (sub : ∀ m, keep m = true → fixed m = true) :
    xs.filter keep = ys.filter keep := by
  have trim (zs : List Move) : (zs.filter fixed).filter keep = zs.filter keep := by
    rw [List.filter_filter]
    apply List.filter_congr
    intro m _
    cases h : keep m with
    | false => simp
    | true => simp [sub m h]
  rw [← trim xs, ← trim ys, same]

/-- Replay outside the donor tiles protects both neighbors of each
    surviving site. A common marker value and the crossing hypotheses
    on the original walk suffice for the two bills. -/
theorem survive (S spoil : Finset ℤ) (r u : ℕ) (head : ℤ) (xs ys : List Move)
    (start plus minus : ℤ → ℕ) (fixed : Move → Bool)
    (large : 2*r ≤ S.card) (loss : spoil.card ≤ r)
    (ok : walk head xs)
    (changed : ∀ s ∈ S, plus s ≠ start s)
    (paid : ∀ s ∈ S, hot u xs s)
    (marker : ∀ s ∉ spoil, plus s = minus s)
    (stable : ∀ s ∉ spoil, ∀ m, s-1 ≤ m.src → m.src ≤ s+1 → fixed m = true)
    (same : xs.filter fixed = ys.filter fixed) :
    ∃ G : Finset ℤ, r ≤ G.card ∧ r*u ≤ xs.length ∧ r*u ≤ ys.length ∧
      ∀ s ∈ G, plus s = minus s ∧ plus s ≠ start s ∧ hot u ys s ∧
        xs.filter (across s) = ys.filter (across s) ∧
        xs.filter (across (s+1)) = ys.filter (across (s+1)) ∧
        xs.filter (leaves s) = ys.filter (leaves s) ∧
        u ≤ (xs.filter (leaves s)).length := by
  let G := S \ spoil
  have size : r ≤ G.card := by
    have cnt := card_sdiff_add_card_inter S spoil
    have bd : (S ∩ spoil).card ≤ spoil.card := card_le_card inter_subset_right
    unfold G
    omega
  have dep (s : ℤ) (hs : s ∈ G) : xs.filter (leaves s) = ys.filter (leaves s) := by
    apply localize same
    intro m h
    simp only [leaves, decide_eq_true_eq] at h
    exact stable s (mem_sdiff.mp hs).2 m (by omega) (by omega)
  have many (s : ℤ) (hs : s ∈ G) : u ≤ (xs.filter (leaves s)).length := by
    obtain ⟨left, right⟩ := paid s (mem_sdiff.mp hs).1
    have counts := balance s head xs ok
    omega
  have many' (s : ℤ) (hs : s ∈ G) : u ≤ (ys.filter (leaves s)).length := by
    rw [← dep s hs]
    exact many s hs
  refine ⟨G, size, Nat.le_trans (Nat.mul_le_mul_right u size) (bill G u xs many),
    Nat.le_trans (Nat.mul_le_mul_right u size) (bill G u ys many'), ?_⟩
  intro s hs
  obtain ⟨hs₁, hs₂⟩ := mem_sdiff.mp hs
  have both (e : ℤ) (adj : e = s ∨ e = s+1) :
      xs.filter (across e) = ys.filter (across e) := by
    apply localize same
    intro m h
    simp only [across, decide_eq_true_eq] at h
    exact stable s hs₂ m (by omega) (by omega)
  have left := both s (Or.inl rfl)
  have right := both (s+1) (Or.inr rfl)
  refine ⟨marker s hs₂, changed s hs₁, ?_, left, right, dep s hs, many s hs⟩
  unfold hot
  rw [← left, ← right]
  exact paid s hs₁

#print axioms fringe
#print axioms singleCharge
#print axioms bill
#print axioms localize
#print axioms survive

end MatchedSites
