import Std

/- Incidences are between candidate encodings and prohibited pairs.
   All sums count multiplicity. -/
namespace TagLayout

variable {α β : Type}

def total (f : α → Nat) : List α → Nat
  | [] => 0
  | a :: as => f a + total f as

theorem add (as : List α) (f g : α → Nat) :
    total (fun a => f a + g a) as = total f as + total g as := by
  induction as with
  | nil => rfl
  | cons a as ih => simp only [total, ih]; omega

theorem aggregate (seeds : List α) (edges : List β) (hit : α → β → Nat) (den : Nat)
    (each : ∀ e ∈ edges, total (fun s => hit s e) seeds * den ≤ seeds.length) :
    total (fun s => total (hit s) edges) seeds * den ≤ seeds.length * edges.length := by
  induction edges with
  | nil =>
    simp only [total, List.length_nil, Nat.mul_zero]
    have zero : total (fun _ : α => 0) seeds = 0 := by
      clear each
      induction seeds with
      | nil => rfl
      | cons a as ih => simp [total, ih]
    rw [zero, Nat.zero_mul]
    exact Nat.le_refl _
  | cons e es ih =>
    have h := each e (by simp)
    have tail := ih (fun e' he => each e' (by simp [he]))
    simp only [total, add, Nat.add_mul, List.length_cons, Nat.mul_succ]
    omega

theorem summed_lower (xs : List α) (f : α → Nat) (den bound : Nat)
    (h : ∀ x ∈ xs, bound ≤ f x * den) :
    xs.length * bound ≤ total f xs * den := by
  induction xs with
  | nil => simp [total]
  | cons a as ih =>
    have step := h a (by simp)
    have tail := ih (fun x hx => h x (by simp [hx]))
    rw [List.length_cons, Nat.succ_mul, total, Nat.add_mul]
    omega

theorem select (seeds : List α) (edges : List β) (hit : α → β → Nat) (den : Nat)
    (hn : 0 < seeds.length)
    (each : ∀ e ∈ edges, total (fun s => hit s e) seeds * den ≤ seeds.length) :
    ∃ s ∈ seeds, total (hit s) edges * den ≤ edges.length := by
  apply Classical.byContradiction
  intro bad
  have h : ∀ s ∈ seeds, edges.length + 1 ≤ total (hit s) edges * den := by
    intro s hs
    exact Nat.lt_of_not_le (fun le => bad ⟨s, hs, le⟩)
  have low := summed_lower seeds (fun s => total (hit s) edges) den (edges.length + 1) h
  have high := aggregate seeds edges hit den each
  rw [Nat.mul_succ] at low
  omega

theorem guarantee (cost den edges size : Nat) (d : 0 < den)
    (budget : cost * den ≤ edges) :
    (4 * edges ≤ size * den → 2 * cost + 2 * cost ≤ size) ∧
    (edges < den → cost = 0) := by
  constructor
  · intro h
    apply Nat.le_of_mul_le_mul_right _ d
    rw [Nat.add_mul, Nat.mul_assoc]
    omega
  · intro h
    by_cases hz : cost = 0
    · exact hz
    have h1 := Nat.mul_le_mul_right den (show 1 ≤ cost by omega)
    rw [Nat.one_mul] at h1
    omega

#print axioms select
#print axioms guarantee
end TagLayout
