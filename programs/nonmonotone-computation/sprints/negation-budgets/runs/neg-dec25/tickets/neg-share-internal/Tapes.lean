import Internal

/-!
Enumerate all prefixes and low words. Each base-four digit records
the two wires of one pair, with the low wire less significant.
-/
namespace Internal

def overlap : Nat → Nat → Bool
  | 0, _ => false
  | m+1, z => decide (z % 4 = 3) || overlap m (z/4)

def hits (m : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => hits m n + (overlap m n).toNat

private theorem step (m k : Nat) : hits (m+1) (4*k) = 3*hits m k + k := by
  induction k with
  | zero => simp [hits]
  | succ k ih =>
    rw [Nat.mul_succ, hits, hits, hits, hits, ih, hits]
    have group (i : Nat) (hi : i < 4) :
        overlap (m+1) (4*k+i) = (decide (i = 3) || overlap m k) := by
      rw [overlap, show (4*k+i)%4 = i by omega, show (4*k+i)/4 = k by omega]
    have first := group 0 (by decide)
    simp only [Nat.add_zero] at first
    rw [group 3 (by decide), group 2 (by decide), group 1 (by decide), first]
    cases overlap m k <;> simp <;> omega

theorem doubled (m : Nat) : hits m (4^m) + 3^m = 4^m := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [Nat.pow_succ, Nat.mul_comm (4^m), step, Nat.pow_succ]
    omega

def tapes (m R S : Nat) (ordered : R ≤ S) (test : Nat → Bool) : Nat → List Row
  | 0 => []
  | z+1 =>
    ⟨false, false, false, by simp⟩ ::
    ⟨false, overlap m z, test z, by simp⟩ ::
    ⟨decide (S ≤ z), decide (R ≤ z), false,
      by simp only [decide_eq_true_eq]; exact Nat.le_trans ordered⟩ ::
    ⟨true, true, test z, by simp⟩ ::
    tapes m R S ordered test z

theorem sizes (m R S : Nat) (ordered : R ≤ S) (test : Nat → Bool) (n : Nat) :
    let rows := tapes m R S ordered test n
    rows.length = 4*n ∧ count Row.u rows = n + (n-S) ∧
    count Row.b rows = n + (n-R) + hits m n ∧
    (count extra rows = 0 ↔ ∀ z < n, overlap m z = true ∨ test z = false) := by
  induction n with
  | zero => simp [tapes, count, hits]
  | succ n ih =>
    dsimp at ih ⊢
    rcases ih with ⟨len, u, b, e⟩
    rw [tapes]
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp [len]; omega
    · simp only [count, u]
      by_cases h : S ≤ n <;> simp [h] <;> omega
    · simp only [count, b, hits]
      by_cases h : R ≤ n <;> simp [h] <;> omega
    · rw [Nat.forall_lt_succ_right]
      simp only [count, extra]
      cases overlap m n <;> cases test n <;> simp [e]



private def digit : Nat → Nat → Nat
  | 0, z => z%4
  | i+1, z => digit i (z/4)

def lo (m z : Nat) : Word (Fin m) := fun i => decide (digit i.val z % 2 = 1)
def hi (m z : Nat) : Word (Fin m) := fun i => decide (digit i.val z ≥ 2)

theorem clean (m z : Nat) :
    overlap m z = false ↔ ∀ i, ¬(lo m z i = true ∧ hi m z i = true) := by
  induction m generalizing z with
  | zero =>
    simp [overlap]
    exact fun i => Fin.elim0 i
  | succ m ih =>
    rw [overlap, Bool.or_eq_false_iff, ih, Fin.forall_fin_succ]
    simp only [lo, hi, Fin.val_zero, Fin.val_succ, digit, decide_eq_true_eq,
      decide_eq_false_iff_not]
    apply and_congr_left
    intro _
    omega

theorem codes (m : Nat) (a b : Word (Fin m)) :
    ∃ z < 4^m, lo m z = a ∧ hi m z = b := by
  induction m with
  | zero =>
    refine ⟨0, by decide, ?_, ?_⟩ <;> funext i <;> exact Fin.elim0 i
  | succ m ih =>
    obtain ⟨z, h, h₀, h₁⟩ := ih (fun i => a i.succ) (fun i => b i.succ)
    let d := (a 0).toNat + 2*(b 0).toNat
    have small : d < 4 := by
      unfold d
      cases a 0 <;> cases b 0 <;> decide
    have div : (4*z+d)/4 = z := by omega
    have rem : (4*z+d)%4 = d := by omega
    refine ⟨4*z+d, by rw [Nat.pow_succ]; omega, ?_, ?_⟩
    · funext i
      cases i using Fin.cases with
      | zero =>
        simp only [lo, Fin.val_zero, digit, rem]
        unfold d
        cases a 0 <;> cases b 0 <;> decide
      | succ k =>
        simp only [lo, Fin.val_succ, digit, div]
        exact congrFun h₀ k
    · funext i
      cases i using Fin.cases with
      | zero =>
        simp only [hi, Fin.val_zero, digit, rem]
        unfold d
        cases a 0 <;> cases b 0 <;> decide
      | succ k =>
        simp only [hi, Fin.val_succ, digit, div]
        exact congrFun h₁ k


variable {m : Nat}

def paired (p : Word (Fin m) → Word (Fin m) → Bool) (x : Word (Fin m))
    (z : Nat) : Bool :=
  decide (∀ i, lo m z i = true ∨ hi m z i = true) && p (lo m z) (hi m z) &&
    decide (∀ i, lo m z i = true ∨ x i = true)

private theorem paired_spec (p : Word (Fin m) → Word (Fin m) → Bool)
    (x : Word (Fin m)) (z : Nat) :
    paired p x z = true ↔
      verify true (fun a b => p a b = true) (lo m z) (hi m z) x := by
  simp only [paired, verify, Bool.and_eq_true, decide_eq_true_eq, true_and, and_assoc]

theorem certificate (f : Word (Fin m) → Prop) (p : Word (Fin m) → Word (Fin m) → Bool)
    (inc : ∀ y x, (∀ i, y i = true → x i = true) → f y → f x)
    (dual : ∀ a b, (∀ i, a i = !(b i)) → (p a b = true ↔ f b))
    (x : Word (Fin m)) :
    f x ↔ ∃ z < 4^m, overlap m z = false ∧ paired p x z = true := by
  rw [witness f (fun a b => p a b = true) (fun _ _ => False) inc dual x]
  constructor
  · rintro ⟨a, b, low, high, outside, pass⟩
    have hb := pass.1
    subst b
    obtain ⟨z, hz, hl, hh⟩ := codes m low high
    refine ⟨z, hz, (clean m z).mpr ?_, (paired_spec p x z).mpr ?_⟩
    · rw [hl, hh]
      exact fun i h => outside (Or.inr (Or.inr ⟨rfl,i,h⟩))
    · rwa [hl, hh]
  · rintro ⟨z, _, noclash, pass⟩
    refine ⟨false,true,lo m z,hi m z,?_,(paired_spec p x z).mp pass⟩
    rintro (⟨bad,_⟩ | ⟨bad,_⟩ | ⟨_,i,pair⟩)
    · contradiction
    · contradiction
    · exact (clean m z).mp noclash i pair


/-- Concrete fair words and the guard and cut formulas of (2) through (4).
The premises are the data promise, the behavior of the evaluator on valid
pairs and the specification of the supplied data score. -/
theorem fair (many : 4 ≤ m)
    (f : Word (Fin m) → Prop) (p : Word (Fin m) → Word (Fin m) → Bool)
    (inc : ∀ y x, (∀ i, y i = true → x i = true) → f y → f x)
    (dual : ∀ a b, (∀ i, a i = !(b i)) → (p a b = true ↔ f b))
    (x : Word (Fin m)) (t : Nat) (small : t ≤ 7) (parity : f x ↔ t % 2 = 1) :
    let M := 4^m
    let R := (M+2)/3 - 3^m
    let S := (2*M+1)/3
    let rows := tapes m R S (balance m many).1 (paired p x) M
    let ones := count (emit t) rows
    let correct := if t % 2 = 0 then rows.length - ones else ones
    rows.length = 4*M ∧ 3*correct ≥ 2*(4*M) := by
  let M := 4^m
  let L := (4*M-1)/3
  let R := (M+2)/3 - 3^m
  let S := (2*M+1)/3
  let rows := tapes m R S (balance m many).1 (paired p x) M
  obtain ⟨len, u, b, zero⟩ := sizes m R S (balance m many).1 (paired p x) M
  have mass : count extra rows = 0 ↔ t % 2 = 0 := by
    rw [zero]
    have spec := (certificate f p inc dual x).symm.trans parity
    constructor
    · intro h
      have nope : t % 2 ≠ 1 := by
        intro e
        obtain ⟨z, hz, no, yes⟩ := spec.mpr e
        rcases h z hz with h₁ | h₂
        · simp [no] at h₁
        · simp [yes] at h₂
      omega
    · intro h z hz
      cases ho : overlap m z <;> cases hp : paired p x z <;> simp
      have := spec.mp ⟨z,hz,ho,hp⟩
      omega
  obtain ⟨rs, sm, big, little, total⟩ := balance m many
  have doub : hits m M + 3^m = M := doubled m
  change R ≤ S at rs
  change S ≤ M at sm
  change 3*M - 3^m - R = 2*L at big
  change 2*M - S = L at little
  change 4*M = 3*L+1 at total
  have sizeU : count Row.u rows = L := u.trans (by omega)
  have sizeB : count Row.b rows = 2*L := b.trans (by omega)
  have correct := twoThirds rows L t small (len.trans total) sizeU sizeB mass
  refine ⟨len, ?_⟩
  exact Nat.le_trans (Nat.mul_le_mul_left 2 (Nat.le_of_eq len.symm)) correct

#print axioms doubled
#print axioms sizes
#print axioms codes
#print axioms certificate
#print axioms fair
end Internal
