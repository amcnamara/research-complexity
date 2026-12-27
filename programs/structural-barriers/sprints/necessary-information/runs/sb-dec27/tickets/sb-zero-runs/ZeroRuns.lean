import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.Data.List.Basic
import Mathlib.Data.List.Count
import Mathlib.Data.List.TakeDrop

namespace ZeroRuns

abbrev Word := List Bool
def zeros (n : ℕ) : Word := List.replicate n false

inductive Action
  | stop
  | take
  | supply (b : Bool)

open Action

/-- State at a request boundary. Checks include those since the previous
request. A rejected computation is represented by stop. -/
structure Feed (S : Type) where
  ask : S → Action
  checks : S → ℕ
  step : S → Bool → S

variable {S : Type} (F : Feed S)

def inverse : S → Word → Option Word
  | q, [] => match F.ask q with
    | take => some (zeros (F.checks q))
    | _ => none
  | q, b :: v => match F.ask q with
    | stop => none
    | take => (fun t => zeros (F.checks q) ++ b :: t) <$> inverse (F.step q b) v
    | supply x => if x = b then
        (fun t => zeros (F.checks q) ++ t) <$> inverse (F.step q b) v
      else none

/-- Interaction with an actual live suffix. The marker is a take only
after all remaining checks have consumed the entire suffix. -/
def feeds : S → Word → Word → Prop
  | q, s, [] => F.ask q = take ∧ s = zeros (F.checks q)
  | q, s, b :: v => match F.ask q with
    | stop => False
    | take => ∃ t, s = zeros (F.checks q) ++ b :: t ∧ feeds (F.step q b) t v
    | supply x => x = b ∧ ∃ t, s = zeros (F.checks q) ++ t ∧ feeds (F.step q b) t v

theorem inverse_exact (q : S) (s v : Word) :
    feeds F q s v ↔ inverse F q v = some s := by
  induction v generalizing q s with
  | nil => cases e : F.ask q <;> simp [feeds, inverse, e, eq_comm]
  | cons b v ih =>
    cases e : F.ask q with
    | stop => simp [feeds, inverse, e]
    | take => cases e' : inverse F (F.step q b) v <;> simp [feeds, inverse, e, ih, e', eq_comm]
    | supply x =>
      by_cases hx : x = b
      · subst x
        cases e' : inverse F (F.step q b) v <;> simp [feeds, inverse, e, ih, e', eq_comm]
      · simp [feeds, inverse, e, hx]

theorem feeds_unique (q : S) (s v w : Word) (h : feeds F q s v) (g : feeds F q s w) :
    v = w := by
  induction v generalizing q s w with
  | nil =>
    simp only [feeds] at h
    cases w with
    | nil => rfl
    | cons b w => simp [feeds, h.1, h.2] at g
  | cons b v ih =>
    cases w with
    | nil =>
      simp only [feeds] at g
      simp [feeds, g.1, g.2] at h
    | cons c w =>
      cases e : F.ask q with
      | stop => simp [feeds, e] at h
      | take =>
        simp only [feeds, e] at h g
        obtain ⟨t, ht, h'⟩ := h
        obtain ⟨u, hu, g'⟩ := g
        have eq := List.append_cancel_left (ht.symm.trans hu)
        obtain ⟨rfl, rfl⟩ := List.cons.inj eq
        rw [ih _ _ _ h' g']
      | supply x =>
        simp only [feeds, e] at h g
        obtain ⟨rfl, t, ht, h'⟩ := h
        obtain ⟨rfl, u, hu, g'⟩ := g
        have eq := List.append_cancel_left (ht.symm.trans hu)
        subst u
        rw [ih _ _ _ h' g']

/-- The first set contains the surviving virtual words. The second
contains the desired real suffixes at the given parity. -/
theorem acceptance_test (q : S) (V P : Finset Word) (output : Word → Word)
    (h : ∀ v ∈ V, inverse F q v = some (output v)) :
    V.image output = P ↔ (∀ v ∈ V, output v ∈ P) ∧ V.card = P.card := by
  have inj : Set.InjOn output V := by
    intro v hv w hw e
    have g := h w hw
    rw [← e] at g
    exact feeds_unique F q (output v) v w
      ((inverse_exact F q _ _).mpr (h v hv)) ((inverse_exact F q _ _).mpr g)
  have ct := Finset.card_image_of_injOn inj
  constructor
  · intro eq
    rw [← eq]
    exact ⟨fun v hv => Finset.mem_image_of_mem output hv, ct.symm⟩
  · rintro ⟨ok, hc⟩
    apply Finset.eq_of_subset_of_card_le _ (by rw [ct, hc])
    intro s hs
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hs
    exact ok v hv

/-- With A the entire sparse positive list, the test applies to all real
inputs including wrong lengths. No oracle for the surviving set is used. -/
theorem decision_test (q : S) (A P : Finset Word) :
    (∀ s, (∃ v ∈ A, feeds F q s v) ↔ s ∈ P) ↔
      (∀ v ∈ A, ∀ s, inverse F q v = some s → s ∈ P) ∧
      (A.filter fun v => (inverse F q v).isSome).card = P.card := by
  let V := A.filter fun v => (inverse F q v).isSome
  let out := fun v => (inverse F q v).getD []
  have h (v) (hv : v ∈ V) : inverse F q v = some (out v) := by
    have hs := (Finset.mem_filter.mp hv).2
    cases e : inverse F q v <;> simp [out, e] at hs ⊢
  have image_iff (s : Word) : s ∈ V.image out ↔ ∃ v ∈ A, feeds F q s v := by
    rw [Finset.mem_image]
    constructor
    · rintro ⟨v, hv, rfl⟩
      exact ⟨v, (Finset.mem_filter.mp hv).1, (inverse_exact F q _ _).mpr (h v hv)⟩
    · rintro ⟨v, hv, ran⟩
      have e := (inverse_exact F q _ _).mp ran
      exact ⟨v, Finset.mem_filter.mpr ⟨hv, by simp [e]⟩, by simp [out, e]⟩
  constructor
  · intro good
    have eq : V.image out = P := Finset.ext fun s => (image_iff s).trans (good s)
    exact ⟨fun v hv s e => (good s).mp ⟨v, hv, (inverse_exact F q _ _).mpr e⟩,
      ((acceptance_test F q V P out h).mp eq).2⟩
  · rintro ⟨ok, hc⟩ s
    have eq := (acceptance_test F q V P out h).mpr
      ⟨fun v hv => ok v (Finset.mem_filter.mp hv).1 _ (h v hv), hc⟩
    rw [← image_iff s, eq]

/-- A word with k ones is a leading gap followed by k pairs consisting
of a one and the length of its following gap. -/
abbrev Gaps := ℕ × List ℕ

def gaps : Word → Gaps
  | [] => (0, [])
  | false :: w => ((gaps w).1 + 1, (gaps w).2)
  | true :: w => (0, (gaps w).1 :: (gaps w).2)

def fromTail : List ℕ → Word
  | [] => []
  | x :: xs => true :: (zeros x ++ fromTail xs)

def unpack (g : Gaps) : Word := zeros g.1 ++ fromTail g.2

theorem reconstruct (w : Word) : unpack (gaps w) = w := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b
    · change zeros ((gaps w).1+1) ++ fromTail (gaps w).2 = false :: w
      unfold zeros
      rw [List.replicate_succ, List.cons_append]
      exact congrArg (List.cons false) ih
    · exact congrArg (List.cons true) ih

theorem gap_count (w : Word) : 1 + (gaps w).2.length = 1 + w.count true := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b <;> simp [gaps, List.count_cons] <;> omega

theorem gap_test (x y : Word) :
    gaps x = gaps y ↔ x = y :=
  ⟨fun e => (reconstruct x).symm.trans ((congrArg unpack e).trans (reconstruct y)),
   congrArg gaps⟩

#print axioms acceptance_test
#print axioms decision_test
#print axioms gap_count
#print axioms gap_test
#print axioms inverse_exact
#print axioms feeds_unique
end ZeroRuns
