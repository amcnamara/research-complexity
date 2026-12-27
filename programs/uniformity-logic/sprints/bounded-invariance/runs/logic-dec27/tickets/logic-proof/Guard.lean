import Std

/-!
Finite work schedule for the one-sided test in proof.md.
Fix a producer. A bound here is a word length (path size divided by two).
An approval is just one result of running a proposed guard with a time cap.
The second stream enumerates the first bad length, independent of the query.
The polynomial is existential and is never an argument to a test.
-/
namespace FiniteSoundness

abbrev Grant := Nat → Nat → Bool
abbrev ErrorStream := Nat → Option Nat

def Frequent (g : Grant) : Prop := ∃ c k : Nat, ∀ i, ∃ j r : Nat,
  i ≤ j ∧ j ≤ r ∧ r ≤ c * (i+1)^k ∧ g j r = true

structure Spec (ok : Nat → Prop) (grant : Grant) (err : ErrorStream) : Prop where
  down : ∀ {i j}, i ≤ j → ok j → ok i
  safe : ∀ j r, grant j r = true → ok j
  exactError : ∀ r t, err r = some t → ∀ i, ok i ↔ i < t
  eventually : (¬ ∀ i, ok i) → ∃ r t, err r = some t
  frequent : (∀ i, ok i) → Frequent grant

def approvals (grant : Grant) (i r : Nat) : Bool :=
  (List.range (r+1)).any (fun j => decide (i ≤ j) && grant j r)

def stage (grant : Grant) (err : ErrorStream) (i r : Nat) : Option Bool :=
  match err r with
  | some t => some (decide (i < t))
  | none => if approvals grant i r then some true else none

/-- Check stages in increasing order. Once a decision is made, keep it. -/
def run (grant : Grant) (err : ErrorStream) (i : Nat) : Nat → Option Bool
  | 0 => stage grant err i 0
  | r+1 =>
    match run grant err i r with
    | some b => some b
    | none => stage grant err i (r+1)

variable {ok : Nat → Prop} {g : Grant} {e : ErrorStream} {i r s : Nat} {b : Bool}

theorem stage_correct (h : Spec ok g e) (hb : stage g e i r = some b) :
    b = true ↔ ok i := by
  unfold stage at hb
  cases he : e r with
  | some t =>
    rw [he] at hb
    cases hb
    simp [h.exactError r t he i]
  | none =>
    rw [he] at hb
    by_cases hg : approvals g i r = true
    · simp [hg] at hb
      simp [approvals, List.any_eq_true] at hg
      obtain ⟨j, _, hij, hj⟩ := hg
      exact iff_of_true hb (h.down hij (h.safe j r hj))
    · simp [hg] at hb

theorem run_correct (h : Spec ok g e) (hb : run g e i r = some b) :
    b = true ↔ ok i := by
  induction r with
  | zero => exact stage_correct h hb
  | succ r ih =>
    rw [run] at hb
    cases hr : run g e i r with
    | none =>
      rw [hr] at hb
      exact stage_correct h hb
    | some a =>
      rw [hr] at hb
      cases hb
      exact ih hr

theorem retains (hrs : r ≤ s) (hb : stage g e i r = some b) :
    ∃ a, run g e i s = some a := by
  induction hrs with
  | refl =>
    cases r with
    | zero => exact ⟨b, hb⟩
    | succ r =>
      rw [run]
      cases run g e i r with
      | none => exact ⟨b, hb⟩
      | some a => exact ⟨a, rfl⟩
  | step _ ih =>
    obtain ⟨a, ha⟩ := ih
    exact ⟨a, by rw [run, ha]⟩

/-- The same capped computation works on good and bad descriptions.
Only the existence proof of its polynomial bound uses the dichotomy. -/
theorem polynomial_stages (h : Spec ok g e) :
    ∃ c k : Nat, ∀ i, ∃ a, run g e i (c * (i+1)^k) = some a ∧ (a = true ↔ ok i) := by
  suffices hh : ∃ c k : Nat, ∀ i, ∃ r b, r ≤ c * (i+1)^k ∧ stage g e i r = some b by
    obtain ⟨c, k, hc⟩ := hh
    refine ⟨c, k, fun i => ?_⟩
    obtain ⟨r, b, hrs, hb⟩ := hc i
    obtain ⟨a, ha⟩ := retains hrs hb
    exact ⟨a, ha, run_correct h ha⟩
  by_cases hall : ∀ i, ok i
  · obtain ⟨c, k, hc⟩ := h.frequent hall
    refine ⟨c, k, fun i => ?_⟩
    obtain ⟨j, r, hij, hjr, hrs, hj⟩ := hc i
    have hg : approvals g i r = true := by
      simp [approvals, List.any_eq_true]
      exact ⟨j, Nat.lt_succ_of_le hjr, hij, hj⟩
    cases he : e r with
    | none => exact ⟨r, true, hrs, by simp [stage, he, hg]⟩
    | some t => exact ⟨r, decide (i < t), hrs, by simp [stage, he]⟩
  · obtain ⟨r, t, he⟩ := h.eventually hall
    exact ⟨r, 0, fun i => ⟨r, decide (i < t), by simp, by simp [stage, he]⟩⟩

/-- This gate models replay after sufficient fuel for the simulation.
An unfinished outer simulation also returns the same default. -/
def gate {α : Type} (g : Grant) (e : ErrorStream) (i r : Nat) (out default : α) : α :=
  match run g e i r with
  | some true => out
  | _ => default

theorem gate_sound (h : Spec ok g e) {α : Type} {valid : α → Prop}
    {out default : α} (hd : valid default) (covers : ok i → valid out) :
    valid (gate g e i r out default) := by
  unfold gate
  cases hr : run g e i r with
  | none => exact hd
  | some a =>
    cases a with
    | false => exact hd
    | true => exact covers ((run_correct h hr).mp rfl)

theorem gate_translates (h : Spec ok g e) (hall : ∀ i, ok i) {α : Type} :
    ∃ c k : Nat, ∀ i (out default : α), gate g e i (c * (i+1)^k) out default = out := by
  obtain ⟨c,k,hck⟩ := polynomial_stages h
  refine ⟨c, k, fun i out default => ?_⟩
  obtain ⟨a, ha, hac⟩ := hck i
  rw [hac.mpr (hall i)] at ha
  simp [gate, ha]

#print axioms run_correct
#print axioms polynomial_stages
#print axioms gate_sound
#print axioms gate_translates

end FiniteSoundness

namespace FiniteSoundness

/-! Eliminate a given allowance of false approvals. Only the number h is
used by the code. The list of erroneous lengths is purely a proof witness. -/

def hits (g : Grant) (i r : Nat) : List Nat :=
  (List.range (r+1)).filter (fun j => decide (i ≤ j) && g j r)

def guarded (g : Grant) (h : Nat) : Grant :=
  fun i r => decide (h < (hits g i r).length)

private theorem count_subset (xs ys : List Nat) (hn : xs.Nodup) (hs : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx,hn⟩ := List.nodup_cons.mp hn
    have hy : x ∈ ys := hs (by simp)
    have hsub : xs ⊆ ys.erase x := by
      intro a ha
      have hne : a ≠ x := by
        intro heq
        subst a
        exact hx ha
      exact (List.mem_erase_of_ne hne).mpr (hs (List.mem_cons_of_mem _ ha))
    have hlen := ih (ys.erase x) hn hsub
    rw [List.length_erase_of_mem hy] at hlen
    have hpos := List.length_pos_of_mem hy
    rw [List.length_cons]
    omega

theorem guarded_safe {ok : Nat → Prop} {g : Grant} {h : Nat}
    (down : ∀ {i j}, i ≤ j → ok j → ok i)
    (exceptions : ∃ xs : List Nat, xs.length ≤ h ∧
      ∀ j r, g j r = true → ok j ∨ j ∈ xs) :
    ∀ i r, guarded g h i r = true → ok i := by
  obtain ⟨xs, hlen, he⟩ := exceptions
  intro i r hgr
  apply Classical.byContradiction
  intro hn
  have hs : hits g i r ⊆ xs := by
    intro j hj
    simp [hits] at hj
    exact (he j r hj.2.2).resolve_left (fun hok => hn (down hj.2.1 hok))
  have nd : (hits g i r).Nodup := List.Pairwise.filter _ List.nodup_range
  have hle := Nat.le_trans (count_subset _ _ nd hs) hlen
  exact Nat.not_lt_of_ge hle (of_decide_eq_true hgr)

/-- One more approval can be sought above the previous time budget.
Iterate a fixed number of times for the given description. -/
private theorem many_hits {g : Grant} (persists : ∀ j r s, r ≤ s → g j r = true → g j s = true)
    (often : Frequent g) (n : Nat) :
    ∃ C K : Nat, ∀ i, ∃ r, i ≤ r ∧ r ≤ C * (i+1)^K ∧ n ≤ (hits g i r).length := by
  obtain ⟨c,k,hg⟩ := often
  induction n with
  | zero =>
    exact ⟨1, 1, fun i => ⟨i, Nat.le_refl _, by simp, Nat.zero_le _⟩⟩
  | succ n ih =>
    obtain ⟨C,K,hprev⟩ := ih
    refine ⟨c * (C+2)^k, K*k, fun i => ?_⟩
    obtain ⟨r, hir, hr, hlen⟩ := hprev i
    obtain ⟨j,s,hj,hjs,hs,hcheck⟩ := hg (r+1)
    have growth : r + 1 + 1 ≤ (C+2) * (i+1)^K := by
      have hpos : 0 < (i+1)^K := Nat.pow_pos (Nat.succ_pos _)
      rw [Nat.add_mul]
      omega
    have bound : s ≤ c * (C+2)^k * (i+1)^(K*k) := by
      have hstep := Nat.le_trans hs (Nat.mul_le_mul_left c (Nat.pow_le_pow_left growth k))
      rw [Nat.mul_pow, ← Nat.mul_assoc, ← Nat.pow_mul] at hstep
      exact hstep
    have hsub : j :: hits g i r ⊆ hits g i s := by
      intro a ha
      rcases List.mem_cons.mp ha with haj | hold
      · subst a
        simp [hits, hcheck]
        omega
      · simp [hits] at hold ⊢
        exact ⟨by omega, hold.2.1, persists a r s (by omega) hold.2.2⟩
    have hnot : j ∉ hits g i r := by
      intro hold
      simp [hits] at hold
      omega
    have hnd : (j :: hits g i r).Nodup :=
      List.nodup_cons.mpr ⟨hnot, List.Pairwise.filter _ List.nodup_range⟩
    have hcount := count_subset _ _ hnd hsub
    rw [List.length_cons] at hcount
    exact ⟨s, by omega, bound, Nat.le_trans (Nat.succ_le_succ hlen) hcount⟩

theorem guarded_frequent {g : Grant} (h : Nat)
    (persists : ∀ j r s, r ≤ s → g j r = true → g j s = true)
    (often : Frequent g) : Frequent (guarded g h) := by
  obtain ⟨C,K,hm⟩ := many_hits persists often (h+1)
  refine ⟨C, K, fun i => ?_⟩
  obtain ⟨r, hir, hr, hh⟩ := hm i
  exact ⟨i, r, Nat.le_refl _, hir, hr, decide_eq_true hh⟩

/-- Combine the false-approval filter with the exact first-error stream. -/
theorem exact_with_allowance {ok : Nat → Prop} {g : Grant} {e : ErrorStream} {h : Nat}
    (down : ∀ {i j}, i ≤ j → ok j → ok i)
    (exceptions : ∃ xs : List Nat, xs.length ≤ h ∧
      ∀ j r, g j r = true → ok j ∨ j ∈ xs)
    (persists : ∀ j r s, r ≤ s → g j r = true → g j s = true)
    (often : (∀ i, ok i) → Frequent g)
    (accurate : ∀ r t, e r = some t → ∀ i, ok i ↔ i < t)
    (eventual : (¬ ∀ i, ok i) → ∃ r t, e r = some t) :
    ∃ c k : Nat, ∀ i, ∃ a, run (guarded g h) e i (c * (i+1)^k) = some a ∧
      (a = true ↔ ok i) :=
  polynomial_stages ⟨down, guarded_safe down exceptions, accurate, eventual,
    fun hall => guarded_frequent h persists (often hall)⟩

#print axioms guarded_safe
#print axioms guarded_frequent
#print axioms exact_with_allowance

end FiniteSoundness
