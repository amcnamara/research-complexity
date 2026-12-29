import Std

/-!
A weighted count for the finite probe-label argument. Each bucket
represents a graph, each cell an assigned input with its translated
output. Clear the same positive denominator in weights and bounds.
No hypotheses about cardinality of the price grid enter this lemma.
-/
namespace WeightedLabels

structure Cell where
  input : Nat
  output : Nat
  ratio : Nat
  positive : 0 < output
  bound : input * input ≤ output * ratio

structure Bucket where
  hits : Nat
  cells : List Cell

def mass (f : Cell → Nat) (b : Bucket) := (b.cells.map f).sum

theorem twice_product (a b : Nat) : 2 * (a*b) ≤ a*a + b*b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨d, rfl⟩ := Nat.le.dest h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d a]
    omega
  · obtain ⟨d, rfl⟩ := Nat.le.dest h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm d b]
    omega

theorem cell_bound (a : Cell) (c : Nat) :
    2*c*a.input ≤ a.ratio + c*c*a.output := by
  apply Nat.le_of_mul_le_mul_left _ a.positive
  calc
    a.output * (2*c*a.input) = 2 * (a.input*(c*a.output)) := by ac_rfl
    _ ≤ a.input*a.input + (c*a.output)*(c*a.output) := twice_product _ _
    _ ≤ a.output*a.ratio + (c*a.output)*(c*a.output) :=
      Nat.add_le_add_right a.bound _
    _ = a.output*(a.ratio + c*c*a.output) := by rw [Nat.mul_add]; ac_rfl

theorem bucket_bound (b : Bucket) (c : Nat) :
    2*c*mass Cell.input b ≤ mass Cell.ratio b + c*c*mass Cell.output b := by
  unfold mass
  induction b.cells with
  | nil => simp
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    have := cell_bound a c
    omega

theorem heaviest (bs : List Bucket) (hn : bs ≠ []) :
    ∃ a ∈ bs, (bs.map (mass Cell.input)).sum ≤ bs.length * mass Cell.input a := by
  induction bs with
  | nil => exact False.elim (hn rfl)
  | cons a t ih =>
    by_cases ht : t = []
    · subst t
      exact ⟨a, by simp, by simp⟩
    obtain ⟨b, hmem, h⟩ := ih ht
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    rcases Nat.le_total (mass Cell.input a) (mass Cell.input b) with he | he
    · exact ⟨b, List.mem_cons_of_mem a hmem, by omega⟩
    · have := Nat.mul_le_mul_left t.length he
      exact ⟨a, by simp, by omega⟩

/-- X sign choices, Z common mass unit, and one bucket per graph.
An alternative must distinguish many sign patterns by its hit blocks.
The analytic mesh estimates and injectivity supply the three bounds. -/
theorem many_hits (bs : List Bucket) (hn : bs ≠ []) (Z X : Nat) (hz : 0 < Z)
    (input : X*Z ≤ 2*(bs.map (mass Cell.input)).sum)
    (output : ∀ b ∈ bs, mass Cell.output b ≤ 3*2^b.hits*Z)
    (ratio : ∀ b ∈ bs, mass Cell.ratio b ≤ 2*X*Z) :
    ∃ b ∈ bs, X ≤ 24 * bs.length * bs.length * 2^b.hits := by
  obtain ⟨b, hb, hw⟩ := heaviest bs hn
  refine ⟨b, hb, ?_⟩
  have lower : X*Z ≤ 2*(bs.length*mass Cell.input b) :=
    Nat.le_trans input (Nat.mul_le_mul_left 2 hw)
  have combine := calc
    4*(X*Z) ≤ 4*(2*(bs.length*mass Cell.input b)) := Nat.mul_le_mul_left 4 lower
    _ = 2*(4*bs.length)*mass Cell.input b := by ac_rfl
    _ ≤ mass Cell.ratio b + (4*bs.length)*(4*bs.length)*mass Cell.output b :=
      bucket_bound b (4*bs.length)
    _ ≤ 2*X*Z + (4*bs.length)*(4*bs.length)*(3*2^b.hits*Z) :=
      Nat.add_le_add (ratio b hb) (Nat.mul_le_mul_left _ (output b hb))
    _ = 2*(X*Z) + 2*((24*bs.length*bs.length*2^b.hits)*Z) := by
      rw [show (24 : Nat) = 4*2*3 by decide]
      congr 1
      · ac_rfl
      · rw [show (4 : Nat) = 2*2 by decide]; ac_rfl
  have hh : X*Z ≤ (24*bs.length*bs.length*2^b.hits)*Z := by omega
  rw [Nat.mul_comm X Z, Nat.mul_comm _ Z] at hh
  exact Nat.le_of_mul_le_mul_left hh hz

#print axioms cell_bound
#print axioms bucket_bound
#print axioms heaviest
#print axioms many_hits

end WeightedLabels
