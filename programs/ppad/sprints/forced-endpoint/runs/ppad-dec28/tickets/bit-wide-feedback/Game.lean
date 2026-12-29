import Order

/- In one class of identical replies, the final symbol has to distinguish
   almost the whole projection onto each coordinate. The projection need
   not be a rectangle and the decoder may depend on the entire tuple. -/
namespace WideGame
open Finset OrderCut

variable {X I G : Type} [Fintype X] [DecidableEq X] {h : ℕ}

def full : (h : ℕ) → Word Bool h
  | 0 => fun _ => true
  | h+1 => put true (full h)

@[simp] lemma full_true (i : Fin h) : full h i = true := by
  induction h with
  | zero => exact Fin.elim0 i
  | succ h ih =>
    cases i using Fin.cases with
    | zero => rfl
    | succ j => simp [full, ih]

def loss (q : ℕ) : ℕ → ℕ
  | 0 => 0
  | h+1 => 2*q^h + q * loss q h

lemma loss_eq (q h : ℕ) : loss q (h+1) = 2*(h+1)*q^h := by
  induction h with
  | zero => simp [loss]
  | succ h ih =>
    rw [loss, ih, pow_succ]
    ring

theorem prune (C : Finset (Word X h)) :
    ∃ D, Good C (full h) D ∧ C.card ≤ D.card + loss (Fintype.card X) h := by
  classical
  induction h with
  | zero =>
    refine ⟨C, ⟨Subset.rfl, ?_, ?_⟩, by simp [loss]⟩
    · rintro ⟨x,hx⟩ _ _
      exact ⟨x,hx,fun i => Fin.elim0 i⟩
    · intro u _ v _ ne
      exact False.elim (ne (Subsingleton.elim _ _))
  | succ h ih =>
    choose D good bound using fun x => ih (fibre C x)
    let q := Fintype.card X
    have mass : C.card ≤ (∑ x, (D x).card) + q * loss q h := by
      calc
        C.card = (pack (fibre C)).card := by rw [rebuild]
        _ = ∑ x, (fibre C x).card := size_pack _
        _ ≤ ∑ x, ((D x).card + loss q h) := sum_le_sum fun x _ => bound x
        _ = _ := by simp [sum_add_distrib,q]
    let U := univ.filter fun x => (D x).Nonempty
    change ∃ E, Good C (put true (full h)) E ∧ C.card ≤ E.card + (2*q^h + q * loss q h)
    by_cases many : 2 < U.card
    · refine ⟨pack D, OrderCut.join good many, ?_⟩
      rw [size_pack]
      omega
    · have zero (x : X) (_ : x ∈ univ) (hx : x ∉ U) : (D x).card = 0 := by
        simp [U,nonempty_iff_ne_empty] at hx
        simp [hx]
      have few : (∑ x, (D x).card) ≤ 2*q^h := by
        rw [← sum_subset (subset_univ U) zero]
        calc
          _ ≤ ∑ _ ∈ U, q^h := sum_le_sum fun x _ => by
            simpa [Word, Fintype.card_fun,q] using card_le_univ (D x)
          _ = U.card*q^h := by simp
          _ ≤ _ := Nat.mul_le_mul_right _ (Nat.le_of_not_lt many)
      exact ⟨∅, ⟨empty_subset _, by simp, by simp⟩, by omega⟩

variable [Fintype G]

def project (F : Finset (I → Word X h)) (i : I) :=
  F.image (fun y => y i)

theorem last_cost (F : Finset (I → Word X h)) (i : I) (offset : ℕ)
    (last : Word X h → G) (out : (I → Word X h) → G → ℕ)
    (pay : ∀ y ∈ F, ∀ x ∈ project F i, ∀ t, agrees (y i) x (full h) t →
      out y (last x) = (offset+t)%2) :
    (project F i).card ≤ Fintype.card G + loss (Fintype.card X) h := by
  obtain ⟨D,g,b⟩ := prune (project F i)
  apply b.trans
  apply Nat.add_le_add_right
  change D.card ≤ Fintype.card G
  rw [← card_univ]
  apply card_le_card_of_injOn last (fun x _ => mem_univ _)
  intro x hx z hz e
  by_contra ne
  obtain ⟨u,hu,t,l,r⟩ := g.sep _ hx _ hz ne
  obtain ⟨y,hy,rfl⟩ := mem_image.mp hu
  have L := pay y hy x (g.sub hx) _ l
  have R := pay y hy z (g.sub hz) _ r
  rw [e] at L
  omega

theorem box [Fintype I] (F : Finset (I → Word X h)) (offset : ℕ)
    (last : I → Word X h → G) (out : (I → Word X h) → G → ℕ)
    (pay : ∀ i, ∀ y ∈ F, ∀ x ∈ project F i, ∀ t, agrees (y i) x (full h) t →
      out y (last i x) = (offset+t)%2) :
    F.card ≤ (Fintype.card G + loss (Fintype.card X) h)^Fintype.card I := by
  classical
  let B := Fintype.card G + loss (Fintype.card X) h
  have sub : F ⊆ Fintype.piFinset (project F) := by
    intro y hy
    apply Fintype.mem_piFinset.mpr
    intro i
    exact mem_image_of_mem _ hy
  calc
    F.card ≤ (Fintype.piFinset (project F)).card := card_le_card sub
    _ = ∏ i, (project F i).card := Fintype.card_piFinset _
    _ ≤ ∏ _ : I, B := prod_le_prod' fun i _ =>
      last_cost F i offset (last i) out (pay i)
    _ = _ := by simp [B]

#print axioms full_true
#print axioms loss_eq
#print axioms prune
#print axioms last_cost
#print axioms box
end WideGame
