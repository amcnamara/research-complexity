import Std

/- Block-level replay. The actual queue is identified with a circle
   starting at the first substituted block before an attempt. -/
namespace ProbeReplay

def anchorSize (s : Nat) := (s-1).log2 + 6

theorem short {r s n : Nat} {read written : Nat → Bool}
    (positive : 1 < s) (wrong : s < r) (sweeps : 4*s ≤ n)
    (first : written 0 = true)
    (only : ∀ i, i < n → read i = true → i = s)
    (overlap : ∀ i, i+r < n → read (i+r) = written i) :
    n ≤ r ∧ anchorSize s < anchorSize r := by
  have bound : n ≤ r := by
    apply Nat.le_of_not_gt
    intro h
    have match₀ := overlap 0 (by omega)
    rw [Nat.zero_add, first] at match₀
    have := only r (by omega) match₀
    omega
  have power := Nat.log2_self_le (show s-1 ≠ 0 by omega)
  have mul : 2^((s-1).log2+1) ≤ r-1 := by
    rw [Nat.pow_succ]
    omega
  have := (Nat.le_log2 (show r-1 ≠ 0 by omega)).mpr mul
  unfold anchorSize
  omega

abbrev Word := Nat → Bool

/- Cuts j = 1,...,r, with r standing for zero. Inspect q previous bits. -/
def Run (w : Word) (r q j : Nat) :=
  ∀ i, i < q → w ((r+j-(i+1)) % r) = false

structure Guarded (w : Word) (q d : Nat) : Prop where
  edge : w 0 = true
  last : w d = true
  noLong : ∀ j, q < j → j ≤ d → ∃ i, i < q ∧ w (j-(i+1)) = true

def Descends (x y : Word) (r j : Nat) :=
  ∃ z, z < r ∧ x ((j+z)%r) = true ∧ y ((j+z)%r) = false ∧
    ∀ i, i < z → x ((j+i)%r) = y ((j+i)%r)

variable {r q d j : Nat} {x y : Word}

theorem unwrap {i : Nat} (hi : i < j) (right : j ≤ r) :
    (r+j-(i+1))%r = j-(i+1) := by
  rw [Nat.add_sub_assoc (by omega), Nat.add_mod_left, Nat.mod_eq_of_lt (by omega)]

theorem beyond (gx : Guarded x q d) (left : 1 ≤ j) (right : j ≤ r)
    (run : Run x r q j) : d+q < j := by
  have start : q < j := by
    apply Nat.lt_of_not_le
    intro h
    have e := run (j-1) (by omega)
    rw [show r+j-(j-1+1) = r by omega, Nat.mod_self, gx.edge] at e
    contradiction
  have past : d < j := by
    apply Nat.lt_of_not_le
    intro h
    obtain ⟨i, hi, one⟩ := gx.noLong j start h
    have e := run i hi
    rw [unwrap (by omega : i < j) right, one] at e
    contradiction
  apply Nat.lt_of_not_le
  intro h
  have e := run (j-d-1) (by omega)
  rw [unwrap (by omega : j-d-1 < j) right, show j-(j-d-1+1) = d by omega,
    gx.last] at e
  contradiction

theorem keep (gx : Guarded x q d) (left : 1 ≤ j) (right : j ≤ r)
    (rest : ∀ i, d ≤ i → i < r → x i = y i) (run : Run x r q j) : Run y r q j := by
  have := beyond gx left right run
  intro i hi
  have eq := run i hi
  rw [unwrap (by omega : i < j) right] at eq ⊢
  exact (rest _ (by omega) (by omega)).symm.trans eq

theorem protectedArc (gx : Guarded x q d) (gy : Guarded y q d)
    (span : 1 < d) (left : 1 ≤ j) (right : j ≤ r)
    (rest : ∀ i, d ≤ i → i < r → x i = y i)
    (before : x 1 = true) (after : y 1 = false) :
    (Run x r q j ↔ Run y r q j) ∧ (Run x r q j → Descends x y r j) := by
  constructor
  · exact ⟨keep gx left right rest, keep gy left right (fun i u v => (rest i u v).symm)⟩
  intro run
  have := beyond gx left right run
  refine ⟨r+1-j, by omega, ?_, ?_, ?_⟩
  · rw [show j+(r+1-j) = r+1 by omega, Nat.add_mod_left, Nat.mod_eq_of_lt (by omega), before]
  · rw [show j+(r+1-j) = r+1 by omega, Nat.add_mod_left, Nat.mod_eq_of_lt (by omega), after]
  · intro i hi
    by_cases last : j+i = r
    · rw [last, Nat.mod_self, gx.edge, gy.edge]
    · rw [Nat.mod_eq_of_lt (by omega : j+i < r)]
      exact rest _ (by omega) (by omega)

#print axioms short
#print axioms protectedArc

/- Assign each oriented word its interval of cumulative costs.
   Even an arbitrary reentry anywhere in a smaller interval is harmless.
   A true update from an untrusted payload is charged from the upper
   endpoint of its interval. -/
structure Range where
  lo : Nat
  hi : Nat
  here : Nat
  first : lo ≤ here
  last : here ≤ hi

inductive Forward : Range → Range → Nat → Prop where
  | paid {x y c} (cost : y.here ≤ x.here+c) : Forward x y c
  | drop {x y c} (earlier : y.hi ≤ x.lo) : Forward x y c
  | untrusted {x y c} (top : x.here = x.hi) (endAtMost : y.here ≤ x.hi) : Forward x y c

inductive Progress : Range → Range → Nat → Prop where
  | here (x) : Progress x x 0
  | step {x y z n c} (old : Progress x y n) (next : Forward y z c) :
      Progress x z (n+c)

theorem passage {x y : Range} {n : Nat} (p : Progress x y n) :
    y.here ≤ x.here+n := by
  induction p with
  | here => simp
  | @step v w _ _ _ next ih =>
    have := v.first
    have := w.last
    cases next <;> omega

#print axioms passage

end ProbeReplay
