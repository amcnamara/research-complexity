import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Fintype.Pigeonhole

/-! The orbit can be instantiated by the subsets reachable after t edges.
The interval assumption concerns indices, even for clocks omitting residues. -/
namespace Scheduled

def ticks (d i : ℕ) := 2*i + 3 + (i+2)^d

private lemma congruent {P i j : ℕ} (d : ℕ) (h : i ≡ j [MOD P]) :
    ticks d i ≡ ticks d j [MOD P] :=
  ((h.mul_left 2).add_right 3).add ((h.add_right 2).pow d)

private lemma period {α : Type} [Fintype α] (s : ℕ → α) (step : α → α)
    (hs : ∀ n, s (n+1) = step (s n)) :
    ∃ P : ℕ, 0 < P ∧ ∀ n ≥ Fintype.card α, s (n+P) = s n := by
  let N := Fintype.card α
  obtain ⟨x,y,hxy,heq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (N+1) => s i.val) (by rw [Fintype.card_fin]; exact Nat.lt_succ_self _)
  have ordered : ∃ a b : ℕ, a < b ∧ b ≤ N ∧ s a = s b := by
    rcases lt_or_gt_of_ne hxy with h | h
    · exact ⟨x.val,y.val,h,Nat.le_of_lt_succ y.isLt,heq⟩
    · exact ⟨y.val,x.val,h,Nat.le_of_lt_succ x.isLt,heq.symm⟩
  obtain ⟨a,b,hab,hb,eq⟩ := ordered
  have shift (k : ℕ) : s (a+k) = s (b+k) := by
    induction k with
    | zero => exact eq
    | succ k ih => rw [← Nat.add_assoc, ← Nat.add_assoc, hs, hs, ih]
  refine ⟨b-a, by omega, ?_⟩
  intro n hn
  change N ≤ n at hn
  have h := shift (n-a)
  rw [show a+(n-a) = n by omega, show b+(n-a) = n+(b-a) by omega] at h
  exact h.symm

private lemma agree {α : Type} {s : ℕ → α} {N P i j : ℕ}
    (per : ∀ n ≥ N, s (n+P) = s n) (hi : N ≤ i) (hj : N ≤ j)
    (h : i ≡ j [MOD P]) : s i = s j := by
  have aux (u v : ℕ) (hu : N ≤ u) (huv : u ≤ v) (hc : u ≡ v [MOD P]) :
      s v = s u := by
    obtain ⟨a, ha⟩ := (Nat.modEq_iff_dvd' huv).mp hc
    have iter (k : ℕ) : s (u+P*k) = s u := by
      induction k with
      | zero => simp
      | succ k ih =>
        rw [Nat.mul_succ, ← Nat.add_assoc, per (u+P*k) (by omega), ih]
    rw [show v = u+P*a by omega]
    exact iter a
  rcases le_total i j with hij | hji
  · exact (aux i j hi hij h).symm
  · exact aux j i hj hji h.symm

theorem scheduled {α : Type} [Fintype α] (s : ℕ → α) (step : α → α)
    (hs : ∀ n, s (n+1) = step (s n)) (accept : α → Prop) (d : ℕ)
    (interval : ∀ N len : ℕ, ∃ b ≥ N, ∀ r < len, accept (s (ticks d (b+r))))
    (j : ℕ) (hj : Fintype.card α ≤ j) : accept (s (ticks d j)) := by
  obtain ⟨P, hp, per⟩ := period s step hs
  obtain ⟨b, hb, yes⟩ := interval (Fintype.card α) P
  let u := j + b*P - b
  have ub : b+u = j + b*P := by
    have := Nat.le_mul_of_pos_right b hp
    unfold u
    omega
  have modp : b+u%P ≡ j [MOD P] := by
    refine ((Nat.mod_modEq u P).add_left b).trans ?_
    rw [ub]
    exact Nat.add_mul_mod_self_right _ _ _
  have eq := agree per (by unfold ticks; omega : Fintype.card α ≤ ticks d (b+u%P))
    (by unfold ticks; omega : Fintype.card α ≤ ticks d j) (congruent d modp)
  rw [← eq]
  exact yes _ (Nat.mod_lt u hp)

theorem deficit {V b n c : ℕ} (hc : 1 ≤ c) (vertices : n = 2*V)
    (votes : b + c = V + 1) : n = 2*b + 2*(c-1) := by omega

#print axioms scheduled
#print axioms deficit
end Scheduled
