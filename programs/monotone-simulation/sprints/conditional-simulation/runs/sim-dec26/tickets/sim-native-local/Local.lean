import Mathlib.Data.Fintype.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Positive placements. Input and output words are their sets of ones. -/
namespace NativeLocal
open Finset

variable {E L : Type*} [DecidableEq E]
variable {f : Finset E → Finset L} {c a : ℕ}

/-- The two changed links can depend on the word. -/
theorem two_fall [DecidableEq L] (inc : Monotone f) (mass : ∀ x, (f x).card = c + 2*x.card)
    {x : Finset E} {e : E} (he : e ∈ x) :
    (f x \ f (x.erase e)).card = 2 := by
  rw [card_sdiff (inc (erase_subset e x)), mass, mass, card_erase_of_mem he]
  have := card_pos.mpr (show x.Nonempty from ⟨e, he⟩)
  omega

/-- A high link that fails at the top minus e certifies e on the entire cube. -/
theorem certifies [Fintype E] (inc : Monotone f)
    {e : E} {l : L} (off : l ∉ f (univ.erase e))
    {x : Finset E} (on : l ∈ f x) : e ∈ x := by
  by_contra miss
  apply off
  apply inc _ on
  intro b hb
  exact mem_erase.mpr ⟨fun h => miss (h ▸ hb), mem_univ _⟩

/-- A certifying link accepting the singleton is a raw coordinate. -/
theorem raw [Fintype E] (inc : Monotone f)
    {e : E} {l : L} (off : l ∉ f (univ.erase e))
    (on : l ∈ f {e}) (x : Finset E) : l ∈ f x ↔ e ∈ x :=
  ⟨certifies inc off, fun h => inc (singleton_subset_iff.mpr h) on⟩

#print axioms two_fall
#print axioms certifies
#print axioms raw
end NativeLocal

namespace NativeLocal
open Finset
variable {E : Type*} [DecidableEq E] {a t s : ℕ}

/-- Each set p too small to pass a fixed pattern leaves a failed link.
One of at most a new coordinates must occur in every passing completion.
Count the s-sets that can pass by their t chosen coordinates. -/
theorem count_extensions (pool : Finset E) (good : Finset (Finset E))
    (sizes : ∀ q ∈ good, q ⊆ pool ∧ q.card = s)
    (step : ∀ p ⊆ pool, p.card < t →
      ∃ b ⊆ pool \ p, b.card ≤ a ∧ ∀ q ∈ good, p ⊆ q → ∃ i ∈ b, i ∈ q) :
    good.card ≤ a^t * Nat.choose (pool.card - t) (s-t) := by
  classical
  let ext (p : Finset E) := good.filter (fun q => p ⊆ q)
  let m := Nat.choose (pool.card - t) (s-t)
  have bound (d : ℕ) (p : Finset E) (hp : p ⊆ pool) (hd : p.card+d=t) :
      (ext p).card ≤ a^d*m := by
    induction d generalizing p with
    | zero =>
      have size : p.card = t := by omega
      rw [pow_zero, one_mul]
      suffices (ext p).card ≤ ((pool \ p).powersetCard (s-t)).card by
        simpa [card_powersetCard, card_sdiff hp, size, m] using this
      apply card_le_card_of_injOn (fun q => q \ p)
      · intro q hq
        obtain ⟨inGood, sub⟩ := mem_filter.mp hq
        obtain ⟨inside, sq⟩ := sizes q inGood
        refine mem_powersetCard.mpr ⟨?_, ?_⟩
        · intro i hi
          exact mem_sdiff.mpr ⟨inside (mem_sdiff.mp hi).1, (mem_sdiff.mp hi).2⟩
        · rw [card_sdiff sub, sq, size]
      · intro q hq r hr eq
        change q \ p = r \ p at eq
        have hq' : p ⊆ q := (mem_filter.mp hq).2
        have hr' : p ⊆ r := (mem_filter.mp hr).2
        ext i
        by_cases hi : i ∈ p
        · exact iff_of_true (hq' hi) (hr' hi)
        · have hh : i ∈ q \ p ↔ i ∈ r \ p := by rw [eq]
          simpa [hi] using hh
    | succ d ih =>
      obtain ⟨b, hb, cb, hit⟩ := step p hp (by omega)
      have cover : ext p ⊆ b.biUnion (fun i => ext (insert i p)) := by
        intro q hq
        obtain ⟨g, sub⟩ := mem_filter.mp hq
        obtain ⟨i, hi, hq'⟩ := hit q g sub
        exact mem_biUnion.mpr ⟨i, hi, mem_filter.mpr ⟨g, insert_subset hq' sub⟩⟩
      apply (card_le_card cover).trans
      have part (i) (hi : i ∈ b) : (ext (insert i p)).card ≤ a^d*m := by
        obtain ⟨inside, fresh⟩ := mem_sdiff.mp (hb hi)
        apply ih _ (insert_subset inside hp)
        rw [card_insert_of_not_mem fresh]
        omega
      apply (card_biUnion_le_card_mul _ _ _ part).trans
      rw [pow_succ', Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ cb
  simpa [ext, m] using bound t ∅ (empty_subset pool) (by simp)

#print axioms count_extensions
end NativeLocal

namespace NativeLocal
open Finset

/-- A family of patterns covering an entire slice must include a pattern
already satisfied with fewer than t additions, under the stated margin. -/
theorem small_pattern {E P : Type*} [DecidableEq E] (pool : Finset E)
    (patterns : Finset P) (accept : P → Finset E → Prop) (a t s : ℕ)
    (cover : ∀ q ⊆ pool, q.card = s → ∃ w ∈ patterns, accept w q)
    (step : ∀ w ∈ patterns, ∀ p ⊆ pool, ¬accept w p →
        ∃ b ⊆ pool \ p, b.card ≤ a ∧
          ∀ q ⊆ pool, p ⊆ q → accept w q → ∃ i ∈ b, i ∈ q)
    (margin : patterns.card * (a^t * Nat.choose (pool.card-t) (s-t))
        < Nat.choose pool.card s) :
    ∃ w ∈ patterns, ∃ p ⊆ pool, p.card < t ∧ accept w p := by
  classical
  by_contra no
  let F (w) := (pool.powersetCard s).filter (accept w)
  have allQ : pool.powersetCard s ⊆ patterns.biUnion F := by
    intro q hq
    obtain ⟨sub, size⟩ := mem_powersetCard.mp hq
    obtain ⟨w, hw, yes⟩ := cover q sub size
    exact mem_biUnion.mpr ⟨w, hw, mem_filter.mpr ⟨hq, yes⟩⟩
  have each (w) (hw : w ∈ patterns) :
      (F w).card ≤ a^t * Nat.choose (pool.card-t) (s-t) := by
    apply count_extensions pool _ (fun _ h => mem_powersetCard.mp (mem_filter.mp h).1)
    intro p hp hsmall
    obtain ⟨b, hb, cb, hit⟩ := step w hw p hp
      (fun yes => no ⟨w, hw, p, hp, hsmall, yes⟩)
    refine ⟨b, hb, cb, ?_⟩
    intro q hq pq
    obtain ⟨qs, yes⟩ := mem_filter.mp hq
    exact hit q (mem_powersetCard.mp qs).1 pq yes
  have h := (card_le_card allQ).trans (card_biUnion_le_card_mul _ _ _ each)
  rw [card_powersetCard] at h
  exact (not_lt_of_ge h) margin

#print axioms small_pattern
end NativeLocal

namespace NativeLocal
open Finset
variable {E L : Type*}

private theorem count_filter {I : Type*} (s : Finset I) (p : I → Prop) [DecidablePred p] :
    (s.filter p).card = ∑ i ∈ s, if p i then (1:ℕ) else 0 := by
  rw [← sum_filter]
  simp

/-- Count the same relation between changes and links in two orders.
Use contexts for fixed-input incidence, or missing labels for one layer. -/
theorem load_bound (rows : Finset E) (cols : Finset L) (rel : E → L → Prop)
    [∀ e l, Decidable (rel e l)] {lo hi : ℕ}
    (left : ∀ e ∈ rows, lo ≤ (cols.filter (rel e)).card)
    (right : ∀ l ∈ cols, (rows.filter (fun e => rel e l)).card ≤ hi) :
    rows.card * lo ≤ cols.card * hi := by
  calc
    _ = ∑ _e ∈ rows, lo := by simp
    _ ≤ ∑ e ∈ rows, (cols.filter (rel e)).card :=
      sum_le_sum left
    _ = ∑ l ∈ cols, (rows.filter (fun e => rel e l)).card := by
      simp only [count_filter]
      exact sum_comm
    _ ≤ ∑ _l ∈ cols, hi := sum_le_sum right
    _ = _ := by simp

/-- The repair bound for any upper bound on the number of changing links. -/
theorem bounded_repair [Fintype E] [DecidableEq E] [DecidableEq L]
    {a d : ℕ} {f : Finset E → Finset L} (inc : Monotone f)
    (small : ∀ x l, l ∈ f x → ∃ u ⊆ x, u.card ≤ a ∧ l ∈ f u)
    {x : Finset E} {e : E} {tested : Finset L}
    (drops : (f x \ f (x.erase e)).card ≤ d)
    (yes : tested ⊆ f x) (none : tested ⊆ f (univ.erase e)) :
    ∃ b : Finset E, e ∉ b ∧ b.card ≤ d*a ∧ tested ⊆ f (x.erase e ∪ b) := by
  classical
  let lost := tested \ f (x.erase e)
  have size : lost.card ≤ d := by
    apply le_trans _ drops
    apply card_le_card
    intro l hl
    obtain ⟨ht, hh⟩ := mem_sdiff.mp hl
    exact mem_sdiff.mpr ⟨yes ht, hh⟩
  have one (l : L) : ∃ u : Finset E, e ∉ u ∧ u.card ≤ a ∧ (l ∈ lost → l ∈ f u) := by
    by_cases hl : l ∈ lost
    · obtain ⟨u, hu, cu, hon⟩ := small _ _ (none (mem_sdiff.mp hl).1)
      exact ⟨u, fun h => (mem_erase.mp (hu h)).1 rfl, cu, fun _ => hon⟩
    · exact ⟨∅, by simp, by simp, fun h => (hl h).elim⟩
  choose u spec using one
  refine ⟨lost.biUnion u, ?_, ?_, ?_⟩
  · intro h
    obtain ⟨l, _, h'⟩ := mem_biUnion.mp h
    exact (spec l).1 h'
  · exact (card_biUnion_le_card_mul _ _ _ (fun l _ => (spec l).2.1)).trans
      (Nat.mul_le_mul_right _ size)
  · intro l ht
    by_cases h : l ∈ f (x.erase e)
    · exact inc subset_union_left h
    have hl : l ∈ lost := mem_sdiff.mpr ⟨ht, h⟩
    exact inc (Subset.trans (show u l ⊆ lost.biUnion u from
      fun _ hu => mem_biUnion.mpr ⟨l, hl, hu⟩) subset_union_right) ((spec l).2.2 hl)

variable [DecidableEq E] {f : Finset E → Finset L} {c a : ℕ}

/-- A repair is a set of at most 2a labels. It excludes e even if some
of the labels added for the two fallen outputs coincide. -/
theorem repair [Fintype E] [DecidableEq L] (inc : Monotone f) (mass : ∀ x, (f x).card = c + 2*x.card)
    (small : ∀ x l, l ∈ f x → ∃ u ⊆ x, u.card ≤ a ∧ l ∈ f u)
    {x : Finset E} {e : E} (he : e ∈ x) {tested : Finset L}
    (yes : tested ⊆ f x) (none : tested ⊆ f (univ.erase e)) :
    ∃ b : Finset E, e ∉ b ∧ b.card ≤ 2*a ∧ tested ⊆ f (x.erase e ∪ b) :=
  bounded_repair inc small (le_of_eq (two_fall inc mass he)) yes none

#print axioms repair
#print axioms load_bound
#print axioms bounded_repair
end NativeLocal
