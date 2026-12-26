import Pointers

/-! An integer test on lists of disjoint groups. Assignment of a valid
tag reduces the parameter by one. At zero, only full injections remain. -/

namespace Extra
open Residual Pointers Finset
open scoped Classical

abbrev Group (t : ℕ) := Finset (Fin t)
abbrev Factor (t : ℕ) := Group t → Tag t → Input t → ℤ

variable {t : ℕ}

def weight (h : Factor t) : List (Group t) → Finset (Tag t) → ℤ → Input t → ℤ
  | [], _, _, _ => 1
  | A::G, U, k, x =>
    (∑ u ∈ U, h A u x * weight h G (U.erase u) k x) - k * weight h G U (k+1) x

theorem remove_valid {x : Input t} {d : Tag t} (hv : Valid x d)
    (G : List (Group t)) (U : Finset (Tag t)) (hd : d ∉ U) (k : ℤ) :
    weight H G (insert d U) (k+1) x = weight H G U k x := by
  induction G generalizing k U with
  | nil => rfl
  | cons A G ih =>
    have step (u : Tag t) (hu : u ∈ U) :
        H A u x * weight H G ((insert d U).erase u) (k+1) x =
          H A u x * weight H G (U.erase u) k x := by
      have ne : d ≠ u := fun e => hd (e.symm ▸ hu)
      have he : (insert d U).erase u = insert d (U.erase u) := by
        ext a
        by_cases e : a = d
        · simp [e,ne]
        simp [e]
      rw [he, ih _ (by simp [hd]) k]
    simp only [weight]
    rw [sum_insert hd,erase_insert hd,
      sum_congr rfl step, permitted hv, one_mul, ih U hd (k+1),add_mul,one_mul]
    omega

def SplitRows (s : ℕ) : List (Group t) → Prop
  | [] => True
  | A::G => s < A.card ∧ (∀ B ∈ G, Disjoint A B) ∧ SplitRows s G

/-- A change made outside a group leaves its factor unchanged. -/
def LocalFactor (h : Factor t) := ∀ (A : Group t) (u : Tag t)
  (i : Fin t) (y : Input t), SingleRow i y → i ∉ A → ∀ x, h A u (x+y) = h A u x

theorem local_H : LocalFactor (t := t) H := by
  intro A u i y hy hi x
  apply prod_congr rfl
  intro j hj
  rw [other i j y hy (fun e => hi (e ▸ hj))]

theorem local_weight {h : Factor t} (locality : LocalFactor h)
    (G : List (Group t)) (U : Finset (Tag t)) (k : ℤ)
    (i : Fin t) (y : Input t) (hy : SingleRow i y)
    (hi : ∀ A ∈ G, i ∉ A) (x : Input t) :
    weight h G U k (x+y) = weight h G U k x := by
  induction G generalizing U k with
  | nil => rfl
  | cons A G ih =>
    have hA : i ∉ A := hi A (by simp)
    have hG : ∀ B ∈ G, i ∉ B := fun B hb => hi B (List.mem_cons_of_mem _ hb)
    simp only [weight,locality A _ i y hy hA,ih _ _ hG]

theorem mass_step {A : Group t} {G : List (Group t)}
    (ha : A.Nonempty) (disj : ∀ B ∈ G, Disjoint A B) (U : Finset (Tag t)) (k : ℤ) :
    (∑ x, weight H (A::G) U k x) = -k * ∑ x, weight H G U (k+1) x := by
  obtain ⟨i,hi⟩ := ha
  have each (u : Tag t) :
      ∑ x, H A u x * weight H G (U.erase u) k x = 0 := by
    apply cancel A i hi u
    intro d
    let y : Input t := (fun l => if l = i then d else 0, 0)
    have hy : SingleRow i y := by intro l hl; simp [y,hl]
    exact ⟨y,hy,by simp [y,readAt],local_weight local_H G _ _ i y hy
      (fun B hb => disjoint_left.mp (disj B hb) hi)⟩
  simp only [weight,sum_sub_distrib,← mul_sum]
  rw [sum_comm]
  simp [each]

theorem nonzero_mass {s : ℕ} {G : List (Group t)} (split : SplitRows s G)
    (U : Finset (Tag t)) (k : ℤ) (hk : 0 < k) :
    ∑ x, weight H G U k x ≠ 0 := by
  induction G generalizing k with
  | nil =>
    simp [weight]
  | cons A G ih =>
    obtain ⟨ha,disj,tail⟩ := split
    rw [mass_step (card_pos.mp (by omega)) disj]
    exact mul_ne_zero (neg_ne_zero.mpr hk.ne') (ih tail (k+1) (by omega))

theorem allocate (s n : ℕ) (U : Group t) (hu : n*(s+1) ≤ U.card) :
    ∃ G : List (Group t), G.length = n ∧ SplitRows s G ∧ ∀ B ∈ G, B ⊆ U := by
  induction n generalizing U with
  | zero => exact ⟨[],rfl,True.intro,by simp⟩
  | succ n ih =>
    rw [Nat.succ_mul] at hu
    obtain ⟨A,sub,hA⟩ := exists_subset_card_eq (show s+1 ≤ U.card by omega)
    have rest : n*(s+1) ≤ (U \ A).card := by rw [card_sdiff sub]; omega
    obtain ⟨G,len,split,inside⟩ := ih (U \ A) rest
    refine ⟨A::G,by simp [len],⟨by omega,?_,split⟩,?_⟩
    · intro B hb
      exact disjoint_left.mpr fun _ ha hb' => (mem_sdiff.mp (inside B hb hb')).2 ha
    · intro B hb
      rcases List.mem_cons.mp hb with rfl | hb
      · exact sub
      · exact (inside B hb).trans sdiff_subset

#print axioms Extra.remove_valid
#print axioms Extra.nonzero_mass
end Extra
