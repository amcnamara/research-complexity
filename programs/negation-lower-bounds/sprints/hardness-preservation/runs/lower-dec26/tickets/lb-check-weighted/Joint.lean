import Join
import Mathlib.Data.Fintype.BigOperators

namespace OrderedReview
open RankSlot
variable {X I J K : Type} [Fintype I] [Fintype J]

def included (v w : Word X) : Prop := ∀ y, v y = true → w y = true

/-- Start after disabling all unselected rows. A is the remaining top
    word. A win between its fixed pins and A must fill some private set.
    Construct the common losing word for each assignment inside the proof. -/
theorem joint (first : J)
    (many : 2 ^ Fintype.card J * (Fintype.card J - 1) < Fintype.card I)
    (h : Word X → Prop) (g : Word X → Bool)
    (below : ∀ w, g w = true → h w)
    (inc : ∀ v w, included v w → g v = true → g w = true)
    (a : J → K → Slot X) (read : J → Word K → Bool)
    (mono : ∀ j v w, (∀ z, v z = true → w z = true) → read j v = true → read j w = true)
    (A R : Word X) (W : I → Word X) (priv : I → X → Prop) (pt : I → J → X)
    (low : g A = false) (base : included R A)
    (win : ∀ i, h (W i)) (sub : ∀ i, included (W i) A)
    (full : ∀ v, included v A →
      (∀ y, A y = true → (∀ i, ¬priv i y) → v y = true) →
      h v → ∃ i, ∀ y, priv i y → v y = true)
    (member : ∀ i j, priv i (pt i j))
    (off : ∀ i y, priv i y → R y ≠ true)
    (separate : ∀ i l, i ≠ l → ∀ y, priv l y → W i y ≠ true)
    (b : Bounds) (D : Nat)
    (ok : ∀ i j z, ∃ T, (a j z).sampled b (W i) R (pt i j) T D ∨
      (a j z).reserved b (W i) R (pt i j) T) :
    ∃ P N, h P ∧ ¬h N ∧ g P = false ∧ g N = false ∧
      ∀ j, answers a read P j = true → answers a read N j = true := by
  classical
  let cut := fun (f : I → J) y => ∃ i, pt i (f i) = y
  let N := fun (f : I → J) y => if cut f y then false else A y
  have inside : ∀ f, included (N f) A := by
    intro f y hv
    by_cases hc : cut f y
    · simp [N, hc] at hv
    simpa [N, hc] using hv
  have lose : ∀ f, ¬h (N f) := by
    intro f yes
    have pins : ∀ y, A y = true → (∀ i, ¬priv i y) → N f y = true := by
      intro y ha safe
      have hn : ¬cut f y := by
        rintro ⟨i, rfl⟩
        exact safe i (member i _)
      simp [N, hn, ha]
    obtain ⟨i, hi⟩ := full _ (inside f) pins yes
    have hc : cut f (pt i (f i)) := ⟨i, rfl⟩
    have := hi _ (member i (f i))
    simp [N, hc] at this
  have hole : ∀ i f y, W i y = true → y ≠ pt i (f i) → N f y = true := by
    intro i f y hy ne
    have hn : ¬cut f y := by
      rintro ⟨l, eq⟩
      by_cases il : i = l
      · subst l
        exact ne eq.symm
      exact separate i l il y (eq ▸ member l (f l)) hy
    simp [N, hn, sub i y hy]
  have back : ∀ f y, R y = true → N f y = true := by
    intro f y hy
    have hn : ¬cut f y := by
      rintro ⟨i, eq⟩
      exact off i y (eq ▸ member i (f i)) hy
    simp [N, hn, base y hy]
  have zero : ∀ v, included v A → g v = false := by
    intro v hv
    cases hv' : g v with
    | false => rfl
    | true => have bad := inc v A hv hv'; simp [low] at bad
  let js := (Finset.univ : Finset J).toList
  let cs := (Finset.univ : Finset (J → Bool)).toList
  let xs := (Finset.univ : Finset I).toList
  have count : cs.length * (js.length - 1) < xs.length := by
    simpa [cs, js, xs, Fintype.card_fun] using many
  obtain ⟨P, Q, hp, hq, eq, result⟩ := RankSlot.compare first js (by simp [js])
    cs xs (Finset.nodup_toList _) count h g a read mono W N R pt
    (by simp [cs]) (fun i _ => win i) lose
    (fun i _ f => (zero _ (sub i)).trans (zero _ (inside f)).symm)
    (fun i _ => hole i) back b D (fun i _ => ok i)
  have gq : g Q = false := by
    cases e : g Q with
    | false => rfl
    | true => exact (hq (below Q e)).elim
  exact ⟨P, Q, hp, hq, eq.trans gq, gq, result⟩

#print axioms joint
end OrderedReview
