import AffineRows
import Decode

/-! Each pointer reads its fixed tag. The solution decoder may additionally
select any bounded number of tags, including one as a special case. -/

namespace Extra
open Residual Pointers Agreement Decoding Finset
open scoped Classical
noncomputable section
variable {t q r n s : ℕ} {V : Type}

abbrev Queries (t n : ℕ) := Fin n → Tag t
abbrev Choices (V : Type) (t n : ℕ) := V → Input t → Queries t n

/-- Stability at the transcript actually taken. Both the queried row set
and the ordered tuple of extra tags are permitted to depend on the input. -/
def BudgetExtra (tag : V → Tag t) (r : ℕ) (a : Answer V t) (K : Log V t)
    (D : Choices V t n) : Prop :=
  ∀ v x, (K v x).card ≤ r ∧ ∀ y, readAt x (tag v) = readAt y (tag v) →
    (∀ j, readAt x (D v x j) = readAt y (D v x j)) →
    (∀ i ∈ K v x, x.2 i = y.2 i) →
      K v y = K v x ∧ D v y = D v x ∧ a v y = a v x

abbrev Index (V : Type) (t n : ℕ) := V × Bool × Group t × Queries t n

def termAt (f p : Pointer V t) (a : Answer V t) (R T K : Log V t) (D : Choices V t n)
    (v : V) (d : Tag t) (j : Index V t n) (x : Input t) : ℤ :=
  if rows R T K v j.1 j.2.1 x = j.2.2.1 ∧ D v x = j.2.2.2 then
    (if a v x = d then 1 else 0) * incidence f p x v j.1 j.2.1
  else 0

variable {tag : V → Tag t} {f p : Pointer V t} {a : Answer V t}
    {R T K : Log V t} {D : Choices V t n}
variable (hf : Budget tag q f R) (hp : Budget tag q p T) (ha : BudgetExtra tag r a K D)
include hf hp ha

theorem log_bound (v u : V) (b : Bool) (x : Input t) :
    (rows R T K v u b x).card ≤ 2*q+r := by
  apply (card_union_le _ _).trans
  refine Nat.add_le_add ?_ (ha v x).1
  rw [two_mul]
  cases b
  · exact (card_union_le _ _).trans (Nat.add_le_add (hf v x).1 (hp u x).1)
  · exact (card_union_le _ _).trans (Nat.add_le_add (hf u x).1 (hp v x).1)

theorem matched (v u : V) (b : Bool) (S : Group t) (W : Queries t n) (x y : Input t)
    (hx : rows R T K v u b x = S ∧ D v x = W)
    (hv : readAt x (tag v) = readAt y (tag v))
    (hz : ∀ z ∈ tag u :: List.ofFn W, readAt x z = readAt y z)
    (hr : ∀ i ∈ S, x.2 i = y.2 i) :
    (rows R T K v u b y = S ∧ D v y = W) ∧ a v y = a v x ∧
      incidence f p y v u b = incidence f p x v u b := by
  have agrees : ∀ i ∈ rows R T K v u b x, x.2 i = y.2 i := by rw [hx.1]; exact hr
  obtain ⟨he,edge⟩ := stable f p R T tag hf hp v u b x y hv (hz _ (by simp))
    (fun i hi => agrees i (mem_union_left _ hi))
  have extra (j : Fin n) : readAt x (D v x j) = readAt y (D v x j) := by
    rw [hx.2]
    exact hz _ (List.mem_cons_of_mem _ (List.mem_ofFn.mpr ⟨j,rfl⟩))
  obtain ⟨hk,hd,ea⟩ := (ha v x).2 y hv extra (fun i hi => agrees i (mem_union_right _ hi))
  exact ⟨⟨by rw [rows,he,hk]; exact hx.1,hd.trans hx.2⟩,ea,edge⟩

theorem term_reads (v u : V) (d : Tag t) (b : Bool) (S : Group t) (W : Queries t n) :
    Sees (tag v) (tag u :: List.ofFn W) S (termAt f p a R T K D v d (u,b,S,W)) := by
  intro x y hv hz hr
  by_cases hx : rows R T K v u b x = S ∧ D v x = W
  · obtain ⟨hy,ea,eg⟩ := matched hf hp ha v u b S W x y hx hv hz hr
    simp only [termAt,if_pos hx,if_pos hy,ea,eg]
  · have hy : ¬ (rows R T K v u b y = S ∧ D v y = W) := by
      intro h
      exact hx (matched hf hp ha v u b S W y x h hv.symm
        (fun z h => (hz z h).symm) (fun i h => (hr i h).symm)).1
    simp only [termAt,if_neg hx,if_neg hy]

variable [Fintype V]

theorem label_zero {G : List (Group t)} (split : SplitRows (s+n+2) G)
    (len : G.length = 2^(n+1)) (v : V) (d : Tag t)
    (bound : ∀ u b x, (rows R T K v u b x).card ≤ s)
    (valid : ∀ x, flow f p x v ≠ 0 → Valid x (a v x)) :
    ∑ x, weight H G univ 1 x * part f p a v d x = 0 := by
  refine transfer (w := tag v) (d := d) split (termAt f p a R T K D v d) _ ?_ ?_ ?_
  · rintro ⟨u,b,S,W⟩
    by_cases hs : S.card ≤ s
    · obtain ⟨C,hw,size,h⟩ := translate (s := s+n+2)
        (term_reads hf hp ha v u d b S W) (by simp; omega)
      refine ⟨C,hw,?_,h⟩
      simpa only [len,List.length_cons,List.length_ofFn] using size
    · have zero : Sees (tag v) (tag u :: List.ofFn W) ∅
          (termAt f p a R T K D v d (u,b,S,W)) := by
        intro x y _ _ _
        have ne (x : Input t) : rows R T K v u b x ≠ S := fun e => hs (e ▸ bound u b x)
        simp [termAt,ne]
      obtain ⟨C,hw,size,h⟩ := translate (s := s+n+2) zero (by simp)
      refine ⟨C,hw,?_,h⟩
      simpa only [len,List.length_cons,List.length_ofFn] using size
  · intro x
    simp only [Index,Fintype.sum_prod_type,part,flow,mul_sum]
    simp [termAt,ite_and]
  · intro x hx
    by_cases e : a v x = d
    · rw [← e]
      apply valid
      intro he
      simp [part,he] at hx
    simp [part,e] at hx

variable (root : V) (source : ∀ x, flow f p x root = -1)
    (correct : ∀ x v, v ≠ root → flow f p x v ≠ 0 → Valid x (a v x))
include source correct

/-- The cost s is for the union of two pointer logs and the reporting decoder log. -/
theorem union_bound
    (bound : ∀ v, v ≠ root → ∀ u b x, (rows R T K v u b x).card ≤ s) :
    t < 2^(n+1)*(s+n+3) := by
  by_contra! tooMany
  obtain ⟨G,len,split,_⟩ := allocate (s+n+2) (2^(n+1)) (univ : Group t)
    (by simpa using tooMany)
  have hz : ∑ x, ∑ v ∈ univ.erase root, ∑ d,
      weight H G univ 1 x * part f p a v d x = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro v hv
    have ne := (mem_erase.mp hv).1
    rw [sum_comm]
    exact sum_eq_zero fun d _ => label_zero hf hp ha split len v d
      (bound v ne) (fun x => correct x v ne)
  have bal (x : Input t) := balance_answers f p a root x (source x)
  simp_rw [← mul_sum,bal,mul_one] at hz
  exact nonzero_mass split univ 1 (by decide) hz

theorem many_extra : t < 2^(n+1)*(2*q+r+n+3) :=
  union_bound hf hp ha root source correct (fun v _ => log_bound hf hp ha v)

/-- The assigned case of one extra transcript-selected residual. -/
theorem one_extra (one : n = 1) : t ≤ 8*q+4*r+15 := by
  have b := many_extra hf hp ha root source correct
  rw [one] at b
  omega

#print axioms Extra.union_bound
#print axioms Extra.many_extra
#print axioms Extra.one_extra
end
end Extra
