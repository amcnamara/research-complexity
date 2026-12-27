import Graded

/-! One sparse grid on the logical ranks, chosen without a table.
The first grid visit of a table run is a prefix event. -/

namespace Slack.Program
open Finset
open scoped Classical
noncomputable section
variable {I V : Type} [DecidableEq I] {n L : ℕ} (P : Program n L I V)

def period (n : ℕ) := 2^(n/2)
def grid [Fintype V] (r : ℕ) := univ.filter fun v => P.rank v % period n = r

theorem sparse [Fintype V] :
    ∃ r < period n, (P.grid r).card * period n ≤ Fintype.card V := by
  have hp : 0 < period n := Nat.two_pow_pos _
  obtain ⟨r, hr, lo⟩ := exists_min_image (range (period n))
    (fun r => (P.grid r).card) (nonempty_range_iff.mpr hp.ne')
  refine ⟨r, mem_range.mp hr, ?_⟩
  calc
    _ = ∑ _s ∈ range (period n), (P.grid r).card := by simp [Nat.mul_comm]
    _ ≤ ∑ s ∈ range (period n), (P.grid s).card := sum_le_sum lo
    _ ≤ Fintype.card V := by
      unfold grid
      rw [sum_card_fiberwise_eq_card_filter univ (range (period n))
        (fun v => P.rank v % period n)]
      exact (card_filter_le _ _).trans (le_of_eq card_univ)

def first (r : ℕ) (x : I → Bool) (i : I) (v : V) : Prop :=
  P.rank v < L ∧ P.path x i (P.rank v) = v ∧
  ∀ u < P.rank v, u % period n = r →
    ∃ a ∈ P.addresses x i, u ≤ a ∧ a < P.rank v

def cuts (v w : V) := P.read w \ P.read v
def hit (r : ℕ) (x : I → Bool) (i : I) (v : V) : Prop :=
  P.first r x i v ∧ i ∈ P.cuts v (P.leave x v)

theorem hit_iff (r : ℕ) (x : I → Bool) (i : I) (v : V) (h : P.first r x i v) :
    P.hit r x i v ↔ P.rank v ≤ P.pos x i i ∧
      ∀ a ∈ P.addresses x i, P.rank v ≤ a → P.pos x i i < a := by
  have exit := P.segment x i (P.rank v) h.1.le
  dsimp only at exit
  rw [h.2.1] at exit
  have p := P.once x i i
  have left := P.seen x i (P.rank v) i
  rw [h.2.1] at left
  rw [hit, and_iff_right h, cuts, mem_sdiff, exit.2.1, P.seen, left]
  constructor
  · rintro ⟨h₁,h₂⟩
    exact ⟨le_of_not_gt h₂, fun a ha hs => h₁.trans_le (exit.2.2.2 a ha hs)⟩
  rintro ⟨h₁,h₂⟩
  refine ⟨?_, not_lt.mpr h₁⟩
  rcases exit.2.2.1 with endRank | addr
  · omega
  exact h₂ _ addr (by omega)

theorem unique (r : ℕ) (x : I → Bool) (i : I) (u v : V)
    (hu : P.rank u % period n = r) (hv : P.rank v % period n = r)
    (a : P.hit r x i u) (b : P.hit r x i v) : u = v := by
  have au := (P.hit_iff r x i u a.1).mp a
  have av := (P.hit_iff r x i v b.1).mp b
  rcases lt_trichotomy (P.rank u) (P.rank v) with h|h|h
  · obtain ⟨j, hj, hlow, hhi⟩ := b.1.2.2 _ h hu
    have := au.2 j hj hlow
    omega
  · exact a.1.2.1.symm.trans ((congrArg (P.path x i) h).trans b.1.2.1)
  obtain ⟨j, hj, hlow, hhi⟩ := a.1.2.2 _ h hv
  have := av.2 j hj hlow
  omega

variable [Fintype V]
theorem captured (r : ℕ) (x : I → Bool) (i : I) (t : ℕ)
    (ht : t ≤ P.pos x i i) (hg : t % period n = r)
    (quiet : ∀ a ∈ P.addresses x i, t ≤ a → P.pos x i i < a) :
    ∃ v ∈ P.grid r, P.hit r x i v := by
  let p := P.pos x i i
  let S := (range (p+1)).filter fun b =>
    b % period n = r ∧ ∀ a ∈ P.addresses x i, b ≤ a → p < a
  have htS : t ∈ S := mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le ht), hg, quiet⟩
  have hn : S.Nonempty := ⟨_, htS⟩
  let s := S.min' hn
  have hs : s ∈ S := S.min'_mem hn
  obtain ⟨hd, eq, clean⟩ := mem_filter.mp hs
  have hsp : s ≤ p := Nat.le_of_lt_succ (mem_range.mp hd)
  have hp : p < L := P.once x i i
  have hsl := hsp.trans_lt hp
  let v := P.path x i s
  have rv : P.rank v = s := P.ranked x i s hsl.le
  have first : P.first r x i v := by
    unfold first
    rw [rv]
    refine ⟨hsl, rfl, ?_⟩
    intro u hu gu
    by_contra! bad
    have um : u ∈ S := mem_filter.mpr ⟨mem_range.mpr (by omega), gu, fun a ha l =>
      clean a ha (bad a ha l)⟩
    exact (not_le.mpr hu) (S.min'_le u um)
  refine ⟨v, mem_filter.mpr ⟨mem_univ _, rv ▸ eq⟩, (P.hit_iff _ _ _ _ first).mpr ?_⟩
  rw [rv]
  exact ⟨hsp, clean⟩

theorem near (r : ℕ) (hr : r < period n) (x : I → Bool) (i : I)
    (miss : ¬∃ v ∈ P.grid r, P.hit r x i v) (hp : period n ≤ P.pos x i i) :
    ∃ a ∈ P.addresses x i, a < P.pos x i i ∧ P.pos x i i ≤ a + period n := by
  let p := P.pos x i i
  let t := r + period n * ((p-r)/period n)
  have h := Nat.mod_add_div (p-r) (period n)
  have hm := Nat.mod_lt (p-r) (show 0 < period n by omega)
  have low : t ≤ p ∧ p < t+period n := by unfold t; change period n ≤ p at hp; omega
  have hg : t % period n = r := by rw [show t = _ from rfl, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hr]
  by_contra! bad
  refine miss (P.captured _ _ _ t low.1 hg ?_)
  intro a ha hat
  have ne : P.pos x i i ≠ a := by
    intro eq
    have none := (mem_filter.mp ha).2
    have some := (P.lookup x i a i (mem_range.mp (mem_filter.mp ha).1)).mpr eq
    rw [none] at some
    contradiction
  by_contra! ge
  have := bad a ha (by omega)
  unfold p at low
  omega

variable [Fintype I]
def early (r : ℕ) (x : I → Bool) :=
  univ.filter fun i => ¬∃ v ∈ P.grid r, P.hit r x i v

theorem early_count (r : ℕ) (hr : r < period n) (x : I → Bool)
    (hn : 8 ≤ n) (hl : L+1 ≤ Fintype.card V) (hf : 2^n ≤ L) :
    n * (P.early r x).card ≤ 336 * Fintype.card V := by
  let data : Traces n L (P.early r x) V := {
    root := P.start
    stop := P.stop
    rank := P.rank
    lag := P.distance x
    read := P.read
    atRank := P.path x
    pivot := fun i => P.pos x i i
    addr := P.addresses x
    start := fun i _ => P.initial x i
    rank_ok := fun i _ => P.ranked x i
    beyond := fun i _ => P.final x i
    progress := fun i _ s t h => ⟨P.monotone x i h, P.progress x i s t⟩
    seen := fun i _ t => P.seen x i t i
    in_range := fun i _ => P.once x i i
    few_addresses := fun i _ => P.addrCount x i
    recent := fun i hi => P.near r hr x i (mem_filter.mp hi).2
    next := fun i _ => P.next x i }
  exact data.volume hn hl hf

#print axioms sparse
#print axioms unique
#print axioms early_count
end
end Slack.Program
