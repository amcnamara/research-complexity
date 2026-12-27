import Std.Tactic

/-!
From individual switch invisibility and finite use to one oracle setting.
Then choose any possibly noncomputable space policy and any fixed slice.
The test bit is true exactly for a timely no at the block experiment.
-/
namespace Windows

abbrev Bits := Nat → Bool
abbrev Test := Nat → Bits → Bool

def finiteUse (E : Test) :=
  ∀ q, ∃ n : Nat, ∀ x y : Bits, (∀ j, j < n → x j = y j) → E q x = E q y

def invisible (E : Test) :=
  ∀ q j, q ≤ j → ∀ x y : Bits, (∀ u, u ≠ j → x u = y u) → E q x = E q y

def mix (x y : Bits) (n j : Nat) := if j < n then y j else x j

theorem triangular {E : Test} (use : finiteUse E) (hide : invisible E)
    (q : Nat) (x y : Bits) (same : ∀ j, j < q → x j = y j) : E q x = E q y := by
  have first : ∀ n, E q x = E q (mix x y n) := by
    intro n
    induction n with
    | zero =>
      have f : mix x y 0 = x := by funext j; simp [mix]
      rw [f]
    | succ n ih =>
      rw [ih]
      by_cases early : n < q
      · have eq : mix x y n = mix x y (n+1) := by
          funext j
          by_cases h : j = n
          · subst j; simp [mix,same n early]
          · have lt : j < n+1 ↔ j < n := by omega
            simp only [mix,lt]
        rw [eq]
      · apply hide q n (by omega)
        intro j neq
        have lt : j < n+1 ↔ j < n := by omega
        simp only [mix,lt]
  obtain ⟨n,h⟩ := use q
  exact (first n).trans (h _ _ (fun j hj => if_pos hj))

def before (E : Test) : Nat → Bits
  | 0 => fun _ => false
  | n+1 => fun j => if j = n then E n (before E n) else before E n j

def setting (E : Test) (j : Nat) := E j (before E j)

theorem already (E : Test) (n j : Nat) (h : j < n) :
    before E n j = setting E j := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [before]
    by_cases eq : j = n
    · subst j
      exact if_pos rfl
    · exact (if_neg eq).trans (ih (by omega))

theorem permanent {E : Test} (use : finiteUse E) (hide : invisible E) (q : Nat) :
    setting E q = E q (setting E) :=
  triangular use hide q _ _ (fun j hj => already E q j hj)

def L (t : Nat) := (t+1).log2 + 1
def window (b : Nat) := 2^(2^b)
def horizon (b : Nat) := 2^(3*2^b)
def cap (b d : Nat) := 2^(d*2^b)

def unbounded (s : Nat → Nat) := ∀ c : Nat, ∃ t, c * (L t)^2 < s t

theorem prefixMax (s : Nat → Nat) (n : Nat) : ∃ c, ∀ t, t < n → s t ≤ c := by
  induction n with
  | zero => exact ⟨0,by intros; omega⟩
  | succ n ih =>
    obtain ⟨a,ha⟩ := ih
    refine ⟨max a (s n),?_⟩
    intro t ht
    by_cases e : t = n
    · subst t; omega
    · have := ha t (by omega)
      omega

theorem spike {s : Nat → Nat} (hs : unbounded s) (n c : Nat) :
    ∃ t, n ≤ t ∧ c * (L t)^2 < s t := by
  obtain ⟨a,ha⟩ := prefixMax s n
  obtain ⟨t,ht⟩ := hs (max a c)
  have le : max a c ≤ max a c * (L t)^2 :=
    Nat.le_mul_of_pos_right _ (Nat.pow_pos (Nat.succ_pos _))
  have l := Nat.mul_le_mul_right ((L t)^2) (Nat.le_max_right a c)
  refine ⟨t,?_,by omega⟩
  by_cases h : t < n
  · have := ha t h
    omega
  · omega

theorem tail (n t : Nat) (h : window n ≤ t) :
    ∃ b, n ≤ b ∧ window b ≤ t ∧ t < window (b+1) := by
  have pos : 0 < t := Nat.lt_of_lt_of_le (Nat.pow_pos (by decide : 0 < 2)) h
  have l : 2^n ≤ t.log2 := by
    have p : 2^(2^n) < 2^(t.log2+1) := Nat.lt_of_le_of_lt h Nat.lt_log2_self
    exact Nat.le_of_not_gt (fun g => Nat.not_lt_of_le
      (Nat.pow_le_pow_right (by decide : 0 < 2) g) p)
  have nz := Nat.lt_of_lt_of_le (Nat.pow_pos (by decide : 0 < 2)) l
  let b := t.log2.log2
  have low : 2^b ≤ t.log2 := Nat.log2_self_le (by omega)
  have high : t.log2 < 2^(b+1) := Nat.lt_log2_self
  refine ⟨b,?_,?_,?_⟩
  · exact Nat.le_of_not_gt (fun g => Nat.not_lt_of_le
      (Nat.le_trans (Nat.pow_le_pow_right (by decide : 0 < 2) g) l) high)
  · exact Nat.le_trans (Nat.pow_le_pow_right (by decide) low) (Nat.log2_self_le (by omega))
  · exact Nat.lt_of_lt_of_le Nat.lt_log2_self (Nat.pow_le_pow_right (by decide) high)

/-- A fixed description. The only machine facts needed are these two
    implications for actual qualifying branches at the given policy.
    There is no assumption about running the policy. -/
structure Slice (E : Test) (s time : Nat → Nat) (accept : Nat → Prop) where
  start : Nat
  block : Nat → Nat → Nat
  timely : ∀ b d, start ≤ b → 4 ≤ d → d ≤ b →
    (E (block b d) (setting E) = true ↔
      time (horizon b) < cap b d ∧ ¬ (∃ t, t ≤ horizon b ∧ accept t))
  onlyOn : ∀ t, accept t → ∃ b d, start ≤ b ∧ 4 ≤ d ∧ d ≤ b ∧
    setting E (block b d) = true ∧ t ≤ horizon b
  available : ∀ b d t, start ≤ b → 4 ≤ d → d ≤ b →
    window b ≤ t → t < window (b+1) → d^2 * (L t)^2 < s t →
    setting E (block b d) = true → accept t

theorem noAcceptance {E : Test} {s time : Nat → Nat} {accept : Nat → Prop}
    (use : finiteUse E) (hide : invisible E) (p : Slice E s time accept) :
    ∀ t, ¬accept t := by
  intro t ht
  obtain ⟨b,d,hb,hd,db,on,within⟩ := p.onlyOn t ht
  rw [permanent use hide] at on
  exact ((p.timely b d hb hd db).mp on).2 ⟨t,within,ht⟩

theorem obstruct {E : Test} {s time : Nat → Nat} {accept : Nat → Prop}
    (use : finiteUse E) (hide : invisible E) (p : Slice E s time accept)
    (hs : unbounded s) (d n : Nat) (hd : 4 ≤ d) :
    ∃ b, n ≤ b ∧ cap b d ≤ time (horizon b) := by
  obtain ⟨t,ht,high⟩ := spike hs (window (max n (max d p.start))) (d^2)
  obtain ⟨b,hb,low,up⟩ := tail _ _ ht
  have none := noAcceptance use hide p
  refine ⟨b,by omega,Nat.le_of_not_gt ?_⟩
  intro quick
  have on := (p.timely b d (by omega) hd (by omega)).mpr
    ⟨quick,by rintro ⟨t',_,ok⟩; exact none _ ok⟩
  rw [← permanent use hide] at on
  exact none t (p.available b d t (by omega) hd (by omega) low up high on)

/-- No bound of the form C(n+2)^a, even just on this one fixed slice. -/
theorem simultaneous {E : Test} (use : finiteUse E) (hide : invisible E)
    (s time : Nat → Nat) (accept : Nat → Prop) (p : Slice E s time accept)
    (hs : unbounded s) (C a : Nat) :
    ∃ n, C*(n+2)^a < time n := by
  obtain ⟨b,hb,slow⟩ := obstruct use hide p hs (4*a+4) C (by omega)
  let m := 2^b
  have pos : 0 < m := Nat.pow_pos (by decide)
  have grow : b < m := Nat.lt_two_pow_self
  have csmall : C < 2^m := Nat.lt_trans (by omega) Nat.lt_two_pow_self
  have big : 2 ≤ 2^(3*m) := Nat.pow_le_pow_right (n := 2) (i := 1) (by decide) (by omega)
  have nx : horizon b + 2 ≤ 2^(4*m) := by
    change 2^(3*m) + 2 ≤ _
    refine Nat.le_trans (show 2^(3*m) + 2 ≤ 2^(3*m+1) from ?_) ?_
    · rw [Nat.pow_succ]; omega
    · exact Nat.pow_le_pow_right (by decide) (by omega)
  have le := Nat.pow_le_pow_left nx a
  have aPos : 0 < (2^(4*m))^a := Nat.pow_pos (Nat.pow_pos (by decide))
  have next := Nat.lt_of_le_of_lt (Nat.mul_le_mul_left C le)
    (Nat.mul_lt_mul_of_pos_right csmall aPos)
  rw [← Nat.pow_mul, ← Nat.pow_add] at next
  refine ⟨horizon b,Nat.lt_of_lt_of_le next (Nat.le_trans ?_ slow)⟩
  apply Nat.pow_le_pow_right (by decide)
  change m+4*m*a ≤ (4*a+4)*m
  rw [Nat.add_mul,Nat.mul_right_comm 4 m a]
  omega

#print axioms permanent
#print axioms obstruct
#print axioms simultaneous
end Windows
