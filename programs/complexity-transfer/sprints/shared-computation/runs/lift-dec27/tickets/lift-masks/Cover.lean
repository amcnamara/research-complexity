import Weighted

/-! Physical sinks with arbitrary overlap. Rank decreases on each edge,
and all predicates on rows and on columns are arbitrary sets. -/
namespace Masks
open Finset
open scoped Classical
noncomputable section
variable {q : ℚ} {n h : ℕ} {V L : Type} [Fintype V]

lemma allRows (n : ℕ) : mass fair (Set.univ : Set (Row n)) = 1 := by
  induction n with
  | zero =>
    unfold mass
    rw [Fintype.sum_subsingleton _ (fun _ => false)]
    simp
  | succ n ih =>
    rw [rows]
    have one (i : Bool) : sec (Set.univ : Set (Row (n+1))) i = Set.univ := rfl
    simp only [one,avg,ih]
    norm_num

lemma allCols (q : ℚ) (n : ℕ) :
    mass (tilted q) (Set.univ : Set (Col n)) = (1-q^3)^n := by
  induction n with
  | zero =>
    unfold mass
    rw [Fintype.sum_subsingleton _ (fun _ => (false,false))]
    simp
  | succ n ih =>
    rw [cols]
    have one (i : Table) : sec (Set.univ : Set (Col (n+1))) i = Set.univ := rfl
    simp only [slice,avg,one,ih,s,pow_succ _ n]
    ring

def charge (q : ℚ) (A : Set (Row n)) (B : Set (Col n)) (x : Row n) (y : Col n) :=
  if x ∈ A ∧ y ∈ B then (∏ i, fair (x i)) * ∏ i, tilted q (y i) else 0

lemma total (q : ℚ) (A : Set (Row n)) (B : Set (Col n)) :
    (∑ x, ∑ y, charge q A B x y) = mass fair A * mass (tilted q) B := by
  unfold mass
  rw [sum_mul]
  apply sum_congr rfl
  intro x _
  rw [mul_sum]
  apply sum_congr rfl
  intro y _
  by_cases hx : x ∈ A <;> by_cases hy : y ∈ B <;> simp [charge,hx,hy]

lemma coverMass (lo : 0 < q) (hi : q < 1) (A : V → Set (Row n)) (B : V → Set (Col n))
    (cover : ∀ x y, ∃ i, x ∈ A i ∧ y ∈ B i) :
    (1-q^3)^n ≤ ∑ i, mass fair (A i) * mass (tilted q) (B i) := by
  have nn (x : Row n) (y : Col n) (i : V) : 0 ≤ charge q (A i) (B i) x y := by
    unfold charge
    split
    · exact mul_nonneg (prod_nonneg fun _ _ => fair0 _)
        (prod_nonneg fun _ _ => tilted0 lo hi _)
    · exact le_rfl
  calc
    _ = ∑ x : Row n, ∑ y, charge q Set.univ Set.univ x y := by
      rw [total, allRows, one_mul, allCols]
    _ ≤ ∑ x : Row n, ∑ y, ∑ i, charge q (A i) (B i) x y := by
      apply sum_le_sum
      intro x _
      apply sum_le_sum
      intro y _
      obtain ⟨i,hx,hy⟩ := cover x y
      have t := single_le_sum (s := univ) (f := fun j => charge q (A j) (B j) x y)
        (fun j _ => nn x y j) (mem_univ i)
      simpa [charge,hx,hy] using t
    _ = _ := by
      simp_rw [← total q (A _) (B _)]
      rw [sum_comm (s := (univ : Finset V))]
      apply sum_congr rfl
      intro x _
      rw [sum_comm]

theorem labels (lo : 0 < q) (hi : q < 1) (S : Row n → L → Prop)
    (hard : ∀ l C, (∀ z, Fits C z → S z l) → h ≤ pins C)
    (A : V → Set (Row n)) (B : V → Set (Col n))
    (cover : ∀ x y, ∃ i, x ∈ A i ∧ y ∈ B i)
    (valid : ∀ i, ∃ l, ∀ x ∈ A i, ∀ y ∈ B i, S (decode x y) l) :
    (1-q^3)^n ≤ (Fintype.card V : ℚ) * s q^h := by
  apply (coverMass lo hi A B cover).trans
  calc
    _ ≤ ∑ _i : V, s q^h := by
      apply sum_le_sum
      intro i _
      obtain ⟨l,hl⟩ := valid i
      apply forbidden lo hi
      intro C inside
      apply hard l C
      intro z fits
      obtain ⟨x,hx,y,hy,rfl⟩ := inside z fits
      exact hl x hx y hy
    _ = _ := by simp

/-- Any finite binary rectangle DAG, enumerated by its physical vertices.
We only need the descending edge that preserves each given pair. -/
theorem sinks (lo : 0 < q) (hi : q < 1) (S : Row n → L → Prop)
    (hard : ∀ l C, (∀ z, Fits C z → S z l) → h ≤ pins C)
    (A : V → Set (Row n)) (B : V → Set (Col n)) (root : V)
    (fullA : ∀ x, x ∈ A root) (fullB : ∀ y, y ∈ B root)
    (rank : V → ℕ) (sink : V → Prop)
    (step : ∀ i, ¬ sink i → ∀ x ∈ A i, ∀ y ∈ B i,
      ∃ j, rank j < rank i ∧ x ∈ A j ∧ y ∈ B j)
    (valid : ∀ i, sink i → ∃ l, ∀ x ∈ A i, ∀ y ∈ B i, S (decode x y) l) :
    (1-q^3)^n ≤ (Fintype.card {i // sink i} : ℚ) * s q^h := by
  apply labels lo hi S hard (fun i : {i // sink i} => A i.val)
    (fun i => B i.val) _ (fun i => valid i.val i.property)
  intro x y
  let D := univ.filter fun i => x ∈ A i ∧ y ∈ B i
  have non : D.Nonempty := ⟨root, mem_filter.mpr ⟨mem_univ _, fullA x, fullB y⟩⟩
  obtain ⟨i, hiD, low⟩ := exists_min_image D rank non
  obtain ⟨hx,hy⟩ := (mem_filter.mp hiD).2
  have fin : sink i := by
    by_contra hn
    obtain ⟨j,less,hx',hy'⟩ := step i hn x hx y hy
    exact (not_le_of_gt less) (low j (mem_filter.mpr ⟨mem_univ _,hx',hy'⟩))
  exact ⟨⟨i,fin⟩,hx,hy⟩

#print axioms sinks
end
end Masks
