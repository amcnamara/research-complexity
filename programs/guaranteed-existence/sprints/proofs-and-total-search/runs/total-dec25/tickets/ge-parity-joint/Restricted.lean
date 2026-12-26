import Counting

/-! Conditioning on row answers. The event counted only asks for validity
outside the frozen set, so a failed constraint survives later changes there. -/
namespace Joint
open Residual Pointers Extra GroupsBound Finset
open scoped Classical
noncomputable section
variable {t : ℕ} {w u : Tag t} {Z : List (Tag t)} {k : ℕ} {S : Group t}

def Rows (S : Group t) (x y : Input t) := ∀ i ∈ S, x.2 i = y.2 i

def Fixed (w : Tag t) (Z : List (Tag t)) (S : Group t) (x y : Input t) :=
  Same w Z x y ∧ Rows S x y

theorem self_fixed (w : Tag t) (Z : List (Tag t)) (S : Group t) (x : Input t) :
    Fixed w Z S x x := ⟨⟨rfl,fun _ _ => rfl⟩,fun _ _ => rfl⟩

theorem Fixed.trans {x y z : Input t} (a : Fixed w Z S x y) (b : Fixed w Z S y z) :
    Fixed w Z S x z :=
  ⟨a.1.trans b.1,fun i hi => (a.2 i hi).trans (b.2 i hi)⟩

def Off (S : Group t) (y : Input t) (u : Tag t) :=
  ∀ i ∉ S, u i ≠ (fun _ => false) ↔ readAt y u i = 0

def massAt (w : Tag t) (Z : List (Tag t)) (S : Group t) (x y : Input t) : ℕ :=
  if Fixed w Z S x y then 1 else 0

theorem positive (w : Tag t) (Z : List (Tag t)) (S : Group t) (x : Input t) :
    0 < ∑ y, massAt w Z S x y := by
  have h := single_le_sum (f := massAt w Z S x) (fun y _ => Nat.zero_le _) (mem_univ x)
  simpa [massAt,self_fixed] using h

theorem restricted (x : Input t) (A : Group t) (apart : ∀ i ∈ A, i ∉ S)
    (free : ∀ i ∈ A, ∀ c : Q, ∃ y, SingleRow i y ∧ readAt y u i = c ∧
      readAt y w = 0 ∧ ∀ z ∈ Z, readAt y z = 0) :
    4^A.card * (∑ y, score u A y * massAt w Z S x y) ≤ 3^A.card * ∑ y, massAt w Z S x y := by
  induction A using Finset.induction_on with
  | empty => simp [score]
  | @insert i A hi ih =>
    let B (y : Input t) := score u A y * massAt w Z S x y
    have step : 4 * (∑ y, ok (u i) (readAt y u i) * B y) ≤ 3 * ∑ y, B y := by
      apply row_step
      intro c
      obtain ⟨d,hd,hit,hw,hz⟩ := free i (mem_insert_self _ _) c
      refine ⟨d,hit,?_⟩
      intro y
      have eq (z : Tag t) (h : readAt d z = 0) : readAt (y+d) z = readAt y z := by
        funext j; simp [read_add,h]
      have same : Same w Z x (y+d) ↔ Same w Z x y := by
        unfold Same
        rw [eq w hw]
        exact and_congr_right fun _ => forall_congr' fun z =>
          forall_congr' fun h => by rw [eq z (hz z h)]
      have stable : score u A (y+d) = score u A y := by
        apply prod_congr rfl
        intro j hj
        rw [other i j d hd (fun e => hi (e ▸ hj))]
      have rows : Rows S x (y+d) ↔ Rows S x y := by
        unfold Rows
        refine forall_congr' fun j => forall_congr' fun h => ?_
        have ne : j ≠ i := fun e => apart i (mem_insert_self _ _) (e ▸ h)
        simp [(hd j ne).2]
      have fixed : Fixed w Z S x (y+d) ↔ Fixed w Z S x y := and_congr same rows
      simp only [B,stable,massAt,fixed]
    have rest := ih (fun j hj => apart j (mem_insert_of_mem hj))
      (fun j hj => free j (mem_insert_of_mem hj))
    have one (y : Input t) :
        score u (insert i A) y * massAt w Z S x y = ok (u i) (readAt y u i) * B y := by
      simp only [score,prod_insert hi,B,mul_assoc]
    simp only [one,card_insert_of_not_mem hi,pow_succ]
    rw [mul_assoc, mul_assoc]
    refine (Nat.mul_le_mul_left _ step).trans ?_
    rw [mul_left_comm, mul_left_comm (3^A.card)]
    exact Nat.mul_le_mul_left _ rest

def countOff (S : Group t) (u : Tag t) (x : Input t) : ℕ := if Off S x u then 1 else 0

theorem off_bound (x : Input t) (out : u ∉ hull w Z) (room : k + S.card + Z.length + 1 ≤ t) :
    4^k * (∑ y, countOff S u y * massAt w Z S x y) ≤ 3^k * ∑ y, massAt w Z S x y := by
  obtain ⟨T,ht,free⟩ := outside_free out
  have avail : k ≤ (S ∪ T)ᶜ.card := by
    have h := card_union_le S T
    rw [card_compl,Fintype.card_fin]; omega
  obtain ⟨A,sub,size⟩ := exists_subset_card_eq avail
  have apart : ∀ i ∈ A, i ∉ S :=
    fun i hi e => mem_compl.mp (sub hi) (mem_union_left _ e)
  have h := restricted (w := w) (Z := Z) (u := u) x A apart
    (fun i hi => free i (fun e => mem_compl.mp (sub hi) (mem_union_right _ e)))
  rw [size] at h
  refine le_trans (Nat.mul_le_mul_left _ (sum_le_sum ?_)) h
  intro y _
  apply Nat.mul_le_mul_right
  by_cases hv : Off S y u
  · have good : score u A y = 1 := prod_eq_one fun i hi => if_pos (hv i (apart i hi))
    simp [countOff,hv,good]
  simp [countOff,hv]

/-- A union bound in a fixed transcript. The center x can be any
realization. The output remains in the transcript, with every tag in C failing outside S. -/
theorem off_avoid (x : Input t) (C : Finset (Tag t)) (out : ∀ u ∈ C, u ∉ hull w Z)
    (room : k + S.card + Z.length + 1 ≤ t) (small : C.card * 3^k < 4^k) :
    ∃ y, Fixed w Z S x y ∧ ∀ u ∈ C, ¬ Off S y u := by
  by_contra no
  let mass := ∑ y, massAt w Z S x y
  have cover : mass ≤ ∑ u ∈ C, ∑ y, countOff S u y * massAt w Z S x y := by
    rw [sum_comm]
    apply sum_le_sum
    intro y _
    by_cases hy : Fixed w Z S x y
    · have ex : ∃ u ∈ C, Off S y u := by
        by_contra none
        exact no ⟨y,hy,fun u hu hv => none ⟨u,hu,hv⟩⟩
      obtain ⟨u,hu,hv⟩ := ex
      have step := single_le_sum (f := fun z => countOff S z y * massAt w Z S x y)
        (s := C) (fun _ _ => Nat.zero_le _) hu
      simpa only [countOff,if_pos hv,one_mul] using step
    simp [massAt,hy]
  have cap : 4^k * mass ≤ C.card * 3^k * mass := by
    refine (Nat.mul_le_mul_left _ cover).trans ?_
    rw [mul_sum,mul_assoc]
    have h := sum_le_sum (s := C) (fun u hu => off_bound (S := S) x (out u hu) room)
    simpa only [sum_const,smul_eq_mul] using h
  exact not_le_of_gt (Nat.mul_lt_mul_of_pos_right small (positive w Z S x)) cap

#print axioms Joint.off_avoid
end
end Joint
