import Hull

/-! Exact counting on the full set of completions of one transcript.
No independence between different candidate tags is assumed. -/

namespace GroupsBound
open Residual Pointers Extra Finset
open scoped Classical
noncomputable section
variable {t : ℕ} {w u : Tag t} {Z : List (Tag t)} {k : ℕ}

def ok (a : W) (b : Q) : ℕ :=
  if (a ≠ (fun _ => false) ↔ b = 0) then 1 else 0

theorem ok_le (a : W) (b : Q) : ok a b ≤ 1 := by unfold ok; split <;> decide

theorem ok_sum (a : W) (b : Q) : (∑ c, ok a (b+c)) ≤ 3 := by
  have perm : (∑ c, ok a (b+c)) = ∑ c, ok a c := Equiv.sum_comp (Equiv.addLeft b) (ok a)
  rw [perm]
  have count : Fintype.card Q = 4 := by simp [Q,Fintype.card_prod,ZMod.card]
  let r : Q := if a = (fun _ => false) then 0 else (0,1)
  have hz : ok a r = 0 := by
    have ne : ((0,1) : Q) ≠ 0 := by decide
    by_cases e : a = (fun _ => false) <;> simp [r,e,ok,ne]
  rw [← add_sum_erase _ _ (mem_univ r),hz,zero_add]
  have bound := sum_le_sum (s := univ.erase r) (fun c _ => ok_le a c)
  simpa [card_erase_of_mem (mem_univ r),count] using bound

theorem row_step (i : Fin t) (u : Tag t) (B : Input t → ℕ)
    (shift : ∀ c : Q, ∃ y, readAt y u i = c ∧ ∀ x, B (x+y) = B x) :
    4 * (∑ x, ok (u i) (readAt x u i) * B x) ≤ 3 * ∑ x, B x := by
  choose y hit fix using shift
  let F (x : Input t) := ok (u i) (readAt x u i) * B x
  have avg (x : Input t) : (∑ c, F (x + y c)) ≤ 3 * B x := by
    simp only [F,fix,read_add,hit,← sum_mul]
    exact Nat.mul_le_mul_right _ (ok_sum _ _)
  have perm (c : Q) : (∑ x, F (x + y c)) = ∑ x, F x :=
    Equiv.sum_comp (Equiv.addRight (y c)) F
  have count : Fintype.card Q = 4 := by simp [Q,Fintype.card_prod,ZMod.card]
  have total := sum_le_sum (s := univ) (fun x _ => avg x)
  rw [sum_comm] at total
  simpa only [perm,sum_const,card_univ,count,smul_eq_mul,← mul_sum] using total

def cell (w : Tag t) (Z : List (Tag t)) (x y : Input t) : ℕ :=
  if Same w Z x y then 1 else 0

theorem cell_pos (w : Tag t) (Z : List (Tag t)) (x : Input t) :
    0 < ∑ y, cell w Z x y := by
  have self : Same w Z x x := ⟨rfl,fun _ _ => rfl⟩
  have h := single_le_sum (f := cell w Z x) (fun y _ => Nat.zero_le _) (mem_univ x)
  simpa [cell,self] using h

def score (u : Tag t) (A : Group t) (y : Input t) : ℕ :=
  ∏ i ∈ A, ok (u i) (readAt y u i)

theorem score_valid {y : Input t} (v : Valid y u) (A : Group t) : score u A y = 1 := by
  exact prod_eq_one fun i _ => if_pos (v i)

theorem conditional (x : Input t) (A : Group t)
    (free : ∀ i ∈ A, ∀ c : Q, ∃ y, SingleRow i y ∧ readAt y u i = c ∧
      readAt y w = 0 ∧ ∀ z ∈ Z, readAt y z = 0) :
    4^A.card * (∑ y, score u A y * cell w Z x y) ≤ 3^A.card * ∑ y, cell w Z x y := by
  induction A using Finset.induction_on with
  | empty => simp [score]
  | @insert i A hi ih =>
    let B (y : Input t) := score u A y * cell w Z x y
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
      simp only [B,stable,cell,same]
    have rest := ih (fun j hj => free j (mem_insert_of_mem hj))
    have one (y : Input t) :
        score u (insert i A) y * cell w Z x y = ok (u i) (readAt y u i) * B y := by
      simp only [score,prod_insert hi,B,mul_assoc]
    simp only [one,card_insert_of_not_mem hi,pow_succ]
    rw [mul_assoc, mul_assoc]
    refine (Nat.mul_le_mul_left _ step).trans ?_
    rw [mul_left_comm, mul_left_comm (3^A.card)]
    exact Nat.mul_le_mul_left _ rest

def hits (u : Tag t) (x : Input t) : ℕ := if Valid x u then 1 else 0

theorem bound_tag (x : Input t) (out : u ∉ hull w Z) (room : k + Z.length + 1 ≤ t) :
    4^k * (∑ y, hits u y * cell w Z x y) ≤ 3^k * ∑ y, cell w Z x y := by
  obtain ⟨T,ht,free⟩ := outside_free out
  have avail : k ≤ Tᶜ.card := by rw [card_compl,Fintype.card_fin]; omega
  obtain ⟨A,sub,size⟩ := exists_subset_card_eq avail
  have h := conditional (w := w) (Z := Z) (u := u) x A
    (fun i hi => free i (mem_compl.mp (sub hi)))
  rw [size] at h
  refine le_trans (Nat.mul_le_mul_left _ (sum_le_sum ?_)) h
  intro y _
  apply Nat.mul_le_mul_right
  by_cases hv : Valid y u
  · simp [hits,hv,score_valid hv]
  simp [hits,hv]

/-- A union bound in a fixed transcript. The center x can be any
realization. The output remains in the transcript, with no valid tag in C. -/
theorem avoid (x : Input t) (C : Finset (Tag t)) (out : ∀ u ∈ C, u ∉ hull w Z)
    (room : k + Z.length + 1 ≤ t) (small : C.card * 3^k < 4^k) :
    ∃ y, Same w Z x y ∧ ∀ u ∈ C, ¬ Valid y u := by
  by_contra no
  let mass := ∑ y, cell w Z x y
  have cover : mass ≤ ∑ u ∈ C, ∑ y, hits u y * cell w Z x y := by
    rw [sum_comm]
    apply sum_le_sum
    intro y _
    by_cases hy : Same w Z x y
    · have ex : ∃ u ∈ C, Valid y u := by
        by_contra none
        exact no ⟨y,hy,fun u hu hv => none ⟨u,hu,hv⟩⟩
      obtain ⟨u,hu,hv⟩ := ex
      have step := single_le_sum (f := fun z => hits z y * cell w Z x y)
        (s := C) (fun _ _ => Nat.zero_le _) hu
      simpa only [hits,if_pos hv,one_mul] using step
    simp [cell,hy]
  have cap : 4^k * mass ≤ C.card * 3^k * mass := by
    refine (Nat.mul_le_mul_left _ cover).trans ?_
    rw [mul_sum,mul_assoc]
    have h := sum_le_sum (s := C) (fun u hu => bound_tag x (out u hu) room)
    simpa only [sum_const,smul_eq_mul] using h
  exact not_le_of_gt (Nat.mul_lt_mul_of_pos_right small (cell_pos w Z x)) cap

def EmptyHull (w : Tag t) (Z : List (Tag t)) (x : Input t) :=
  ∀ u ∈ hull w Z, ¬ Valid x u

theorem extend (x : Input t) (empty : EmptyHull w Z x) (z : Tag t)
    (room : k + Z.length + 1 ≤ t) (small : 2^Z.length * 3^k < 4^k) :
    ∃ y, Same w Z x y ∧ EmptyHull w (z::Z) y := by
  let C := hull w (z::Z) \ hull w Z
  have sub : C ⊆ (hull w Z).image (flipTag w z) := by
    intro u h
    obtain ⟨a,b⟩ := mem_sdiff.mp h
    rw [hull] at a
    exact (mem_union.mp a).resolve_left b
  have le : C.card ≤ 2^Z.length :=
    (card_le_card sub).trans (card_image_le.trans (card_hull w Z))
  obtain ⟨y,h,hy⟩ := avoid x C (fun _ ha => (mem_sdiff.mp ha).2) room
    (lt_of_le_of_lt (Nat.mul_le_mul_right _ le) small)
  refine ⟨y,h,?_⟩
  intro u hu
  by_cases old : u ∈ hull w Z
  · have bad := empty u old
    unfold Valid at bad ⊢
    rw [← h.hull_eq old]
    exact bad
  exact hy u (mem_sdiff.mpr ⟨hu,old⟩)

#print axioms GroupsBound.bound_tag
#print axioms GroupsBound.extend
end
end GroupsBound
