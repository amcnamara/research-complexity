import SourceTail

/-!
Clocking is an auxiliary state expansion in the lower bound. It never
modifies the time of a run that ends by the deadline.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section

variable {Q : Type} {N L : ℕ} {M : Machine Q} {y : Word N}

def timed (M : Machine Q) (L : ℕ) : Machine (Q × Fin (L+1)) where
  start := (M.start, 0)
  final q := M.final q.1
  step q i a q' b adv dir :=
    M.step q.1 i a q'.1 b adv dir ∧ q'.2.val = q.2.val + 1

theorem untime (h : accepts (timed M L) y) : fast M L y := by
  obtain ⟨t,a,r⟩ := h
  have clock (i : ℕ) (hi : i ≤ t) : (a.q i).2.val = i := by
    induction i with
    | zero => rw [r.start]; rfl
    | succ i ih =>
      obtain ⟨_,_,s,_,_⟩ := r.next i hi
      exact s.2.trans (congrArg Nat.succ (ih (by omega)))
  have ht : t ≤ L := (clock t le_rfl) ▸ Nat.le_of_lt_succ (a.q t).2.isLt
  let a' : Path Q := ⟨fun i => (a.q i).1, a.p, a.h, a.tape⟩
  refine ⟨t,ht,a',congrArg Prod.fst r.start,r.zero,r.home,r.blank,?_,r.idle,r.accept⟩
  intro i hi
  obtain ⟨v,d,s,b,c⟩ := r.next i hi
  exact ⟨v,d,s.1,b,c⟩

theorem timeRun (h : fast M L y) : fast (timed M L) L y := by
  obtain ⟨t,ht,a,r⟩ := h
  let clock (i : ℕ) : Fin (L+1) := ⟨min i L, by omega⟩
  let a' : Path (Q × Fin (L+1)) := ⟨fun i => (a.q i, clock i), a.p, a.h, a.tape⟩
  refine ⟨t,ht,a',Prod.ext r.start ?_,r.zero,r.home,r.blank,?_,r.idle,r.accept⟩
  · exact Fin.ext (Nat.zero_min _)
  · intro i hi
    obtain ⟨v,d,s,b,c⟩ := r.next i hi
    refine ⟨v,d,⟨s,?_⟩,b,c⟩
    change min (i+1) L = min i L + 1
    omega

theorem clockWidth {n b D : ℕ} [Fintype Q] (q : Fintype.card Q ≤ 2^n)
    (dp : 0 < D) (bn : b ≤ 2^n) (time : 4096*D*L ≤ 2^n*b) :
    Fintype.card (Q × Fin (L+1)) ≤ 2^(3*n) := by
  have le : 4096*L ≤ 2^n * 2^n :=
    (Nat.mul_le_mul_right L (show 4096 ≤ 4096*D by omega)).trans
      (time.trans (Nat.mul_le_mul_left _ bn))
  have pos : 0 < 2^n * 2^n := by positivity
  rw [Fintype.card_prod, Fintype.card_fin, pow_mul']
  have lc : L+1 ≤ 2^n * 2^n := by omega
  exact (Nat.mul_le_mul q lc).trans (by ring_nf; exact le_rfl)

/-- Source first, deadline second, machine third. Only acceptance through
that deadline has to be contained in the YES catalogue. -/
theorem deadlineSource (n m : ℕ) (hn : 8 ≤ n)
    (lo : 2097152*n^3 ≤ m) (hi : 64*n*m ≤ 2^n) :
    let b := rowWidth n m (Nat.log 2 (roundCount n m))
    ∃ I : Finset (Word (2^n)), I.Nonempty ∧ I ⊆ yes (ordinary n) m ∧
      ∀ (D L : ℕ), n ≤ D → 4096*D ≤ b → 4096*D*L ≤ 2^n*b →
        ∀ (Q : Type) [Fintype Q] (M : Machine Q), Fintype.card Q ≤ 2^n →
          (∀ y, fast M L y → y ∈ yes (ordinary n) m) →
          #{y ∈ I | fast M L y} * 2^(128*D) ≤ I.card := by
  have w : Window (2^n) n m := ⟨by omega,lo,hi⟩
  obtain ⟨B,u,hB⟩ := fieldBasis n w.1
  obtain ⟨ne,ys,tail⟩ := distinctSource n m hn lo hi B u hB
  intro b
  refine ⟨_,ne,ys,?_⟩
  intro D L nd fit time R inst A q sound
  have bm : b ≤ m := by
    obtain ⟨gp,gn,_⟩ := logBudget w
    exact (rowParams w hn gp gn).2.1
  have mn : 64*m ≤ 2^n := by
    exact (Nat.mul_le_mul_right m (show 64 ≤ 64*n by omega)).trans hi
  have np : 4096*n ≤ 2^n := by omega
  have mp : 0 < m := by omega
  have small : (yes (ordinary n) m).card ≤ 2^(2^n / 2) := by
    apply ((yesSize (ordinary n) m).trans (description_bound w.1 mp (by omega))).trans
    exact Nat.pow_le_pow_right (by decide) (show 6*n*m ≤ 2^n / 2 by
      have h : 64*(n*m) ≤ 2^n := by rwa [← mul_assoc]
      rw [mul_assoc]
      omega)
  have cw := clockWidth q (show 0 < D by omega) (show b ≤ 2^n by omega) time
  have f := (tail D L nd fit time _ (timed A L) cw _ small
    (fun y r => sound y (untime r))).2
  refine (Nat.mul_le_mul_right _ (card_le_card ?_)).trans f
  intro y hy
  exact mem_filter.mpr ⟨(mem_filter.mp hy).1, timeRun (mem_filter.mp hy).2⟩

def publishedLimit (n m : ℕ) := 2^n * m * Nat.log 2 m / (268435456*n^2)

/-- At the exact inclusive deadline used in universalSource, every
deadline-sound machine misses all but at most an inverse 128th power. -/
theorem atPublishedLimit (n m : ℕ) (hn : 8 ≤ n)
    (lo : 2097152*n^3 ≤ m) (hi : 64*n*m ≤ 2^n) :
    ∃ I : Finset (Word (2^n)), I.Nonempty ∧ I ⊆ yes (ordinary n) m ∧
      ∀ (Q : Type) [Fintype Q] (M : Machine Q), Fintype.card Q ≤ 2^n →
        (∀ y, fast M (publishedLimit n m) y → y ∈ yes (ordinary n) m) →
        #{y ∈ I | fast M (publishedLimit n m) y} * 2^(128*n) ≤ I.card := by
  have w : Window (2^n) n m := ⟨by omega,lo,hi⟩
  obtain ⟨I, ne, ys, tail⟩ := deadlineSource n m hn lo hi
  obtain ⟨gp,gn,logs⟩ := logBudget w
  obtain ⟨fit,_,_,mg⟩ := rowParams w hn gp gn
  refine ⟨I, ne, ys, tail n _ le_rfl fit ?_⟩
  have le : publishedLimit n m * (268435456*n^2) ≤ 2^n*m*Nat.log 2 m :=
    Nat.div_mul_le_self _ _
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 65536*n by omega)
  linarith only [le, Nat.mul_le_mul_left (2^n*m) logs,
    Nat.mul_lt_mul_of_pos_left mg (show 0 < 2^n by positivity)]

end
end Transport

#print axioms Transport.untime
#print axioms Transport.timeRun
#print axioms Transport.clockWidth
#print axioms Transport.deadlineSource
#print axioms Transport.atPublishedLimit
