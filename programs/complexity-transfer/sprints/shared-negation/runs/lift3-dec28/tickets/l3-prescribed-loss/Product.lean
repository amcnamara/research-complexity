import Pack
import Local

namespace PrescribedLoss.Product
open Finset LocalCost

def front (a : ℕ) (X : Word) := X ∩ range a
def back (a : ℕ) (X : Word) := X \ range a

theorem frontBit {p a : ℕ} {X : Word} (l : p < a) : p ∈ front a X ↔ p ∈ X := by
  simp [front,l]

theorem backBit {p a : ℕ} {X : Word} (l : a ≤ p) : p ∈ back a X ↔ p ∈ X := by
  simp [back,not_lt_of_ge l]

variable {A : Finset ℕ} {dest : ℕ → ℕ} {S : Finset Word} {a b : ℕ}

/-- The different prefixes of the whole list still obey every exclusion. -/
theorem prefixes (pair : ∀ i ∈ A, i < dest i ∧ dest i ∉ A)
    (ok : Avoid A dest S) (a : ℕ) : Avoid A dest (S.image (front a)) := by
  intro X x Y y i edge one zero first only
  obtain ⟨U,hu,rfl⟩ := mem_image.mp x
  obtain ⟨V,hv,rfl⟩ := mem_image.mp y
  have d : dest i < a := mem_range.mp (mem_inter.mp one).2
  have l := (pair i edge).1
  refine ok U hu V hv i edge ((frontBit d).mp one) ((frontBit d).not.mp zero) ?_ ?_
  · intro p hp
    have h := first p hp
    simpa only [frontBit (show p < a by omega)] using h
  · intro p hp
    have h := only p hp
    simpa only [frontBit (show p < a by omega)] using h

def slice (a : ℕ) (S : Finset Word) (Z : Word) :=
  S.filter (fun X => front a X = Z)

theorem agree {X Y Z : Word} (x : X ∈ slice a S Z) (y : Y ∈ slice a S Z)
    {p : ℕ} (lt : p < a) : p ∈ X ↔ p ∈ Y := by
  have h := (mem_filter.mp x).2.trans (mem_filter.mp y).2.symm
  rw [← frontBit lt, ← frontBit (X := Y) lt, h]

theorem tailCount (a : ℕ) (S : Finset Word) (Z : Word) :
    ((slice a S Z).image (back a)).card = (slice a S Z).card := by
  apply card_image_of_injOn
  intro X x Y y eq
  ext p
  by_cases lt : p < a
  · exact agree x y lt
  · have le := Nat.le_of_not_lt lt
    rw [← backBit le, ← backBit (X := Y) le, eq]

/-- For a fixed earlier prefix, forbidding a comparison passes to the
whole suffix. Arbitrary other drops in the suffix are permitted. -/
theorem tails (pair : ∀ i ∈ A, i < dest i ∧ dest i ∉ A)
    (diff : ∀ i ∈ A, ∀ j ∈ A, dest i = dest j → i = j)
    (sub : S ⊆ (range b).powerset) (ok : Avoid A dest S) (a : ℕ) (Z : Word) :
    Test (range b \ range a) (inside A dest a b) dest
      ((slice a S Z).image (back a)) := by
  constructor
  · intro U u
    obtain ⟨X,x,rfl⟩ := mem_image.mp u
    apply mem_powerset.mpr
    intro p hp
    obtain ⟨m,n⟩ := mem_sdiff.mp hp
    exact mem_sdiff.mpr ⟨mem_powerset.mp (sub (mem_filter.mp x).1) m,n⟩
  · intro i e
    obtain ⟨h,l,r⟩ := mem_filter.mp e
    obtain ⟨lt,out⟩ := pair i h
    refine ⟨lt,?_,?_,fun m => out (mem_filter.mp m).1⟩
    · simp only [mem_sdiff,mem_range]; omega
    · simp only [mem_sdiff,mem_range]; omega
  · exact fun i u j v => diff i (mem_filter.mp u).1 j (mem_filter.mp v).1
  · intro U u V v i e one zero first only
    obtain ⟨X,x,rfl⟩ := mem_image.mp u
    obtain ⟨Y,y,rfl⟩ := mem_image.mp v
    obtain ⟨h,l,_⟩ := mem_filter.mp e
    have lt := (pair i h).1
    have d : a ≤ dest i := by omega
    refine ok X (mem_filter.mp x).1 Y (mem_filter.mp y).1 i h
      ((backBit d).mp one) ((backBit d).not.mp zero) ?_ ?_
    · intro p hp
      by_cases m : p < a
      · exact agree x y m
      · simpa only [backBit (Nat.le_of_not_lt m)] using first p hp
    · intro p hp
      by_cases m : p < a
      · have ne : p ≠ i := by omega
        simp [agree x y m,ne]
      · simpa only [backBit (Nat.le_of_not_lt m)] using only p hp

theorem upper (pair : ∀ i ∈ A, i < dest i ∧ dest i ∉ A)
    (diff : ∀ i ∈ A, ∀ j ∈ A, dest i = dest j → i = j)
    {k v : ℕ} (pk : Pack A dest k v) (sub : S ⊆ (range k).powerset)
    (ok : Avoid A dest S) :
    v*S.card^10 ≤ (2^k)^10 := by
  induction pk generalizing S with
  | base p =>
    have h := card_le_card sub
    rw [card_powerset,card_range] at h
    rw [one_mul]
    exact Nat.pow_le_pow_left h _
  | @step l r w _ lt ih =>
    by_cases ne : S.Nonempty
    · let F := S.image (front l)
      have small : F ⊆ (range l).powerset := by
        intro U u
        obtain ⟨X,_,rfl⟩ := mem_image.mp u
        exact mem_powerset.mpr inter_subset_right
      have left := ih small (prefixes pair ok l)
      obtain ⟨X,hx⟩ := ne
      obtain ⟨Z,_,size⟩ := populous S F (front l)
        (fun _ m => mem_image_of_mem _ m) ⟨_,mem_image_of_mem _ hx⟩
      have right := interval (tails pair diff sub ok l Z)
      rw [tailCount,card_sdiff (range_mono lt.le),card_range,card_range] at right
      let m := (inside A dest l r).card + 1
      change S.card ≤ F.card * (slice l S Z).card at size
      calc
        _ ≤ (w*m) * (F.card * (slice l S Z).card)^10 :=
          Nat.mul_le_mul_left _ (Nat.pow_le_pow_left size _)
        _ = (w*F.card^10) * (m*(slice l S Z).card^10) := by ring
        _ ≤ (2^l)^10 * (2^(r-l))^10 := Nat.mul_le_mul left right
        _ = _ := by rw [← mul_pow, ← pow_add, Nat.add_sub_of_le lt.le]
    · rw [not_nonempty_iff_eq_empty.mp ne,card_empty,zero_pow (by decide : 10 ≠ 0),mul_zero]
      exact Nat.zero_le _

/-- Both directions on every ordered matching, with the exact same product.
The two numerical exponents are absolute. No circuit or lifting inputs. -/
theorem prescribedLoss {k : ℕ} (pair : ∀ i ∈ A, i < dest i ∧ dest i < k ∧ dest i ∉ A)
    (diff : ∀ i ∈ A, ∀ j ∈ A, dest i = dest j → i = j) :
    ∃ v, Pack A dest k v ∧ (∀ z, Pack A dest k z → z ≤ v) ∧
      (∀ S ⊆ (range k).powerset, Avoid A dest S → v*S.card^10 ≤ (2^k)^10) ∧
      ∃ S ⊆ (range k).powerset, Avoid A dest S ∧ 2^k ≤ v^24 * S.card := by
  have valid := fun i (h : i ∈ A) =>
    And.intro (pair i h).1 (pair i h).2.2
  refine ⟨Pack.best A dest k,Pack.attains _ _ _,fun _ => Pack.dominated,
    fun _ => upper valid diff (Pack.attains _ _ _),?_⟩
  obtain ⟨S,sub,legal,size⟩ := Pack.largeList pair
  refine ⟨S,sub,?_,size⟩
  intro X hx Y hy i hi _ _ first only
  exact legal X hx Y hy i (dest i) ⟨hi,rfl⟩ (pair i hi).1 first only

#print axioms prefixes
#print axioms tails
#print axioms upper
#print axioms prescribedLoss
end PrescribedLoss.Product
