import Mathlib.Data.Real.Archimedean
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/- Exact common-list certificates by tabulating signed digit sums. -/
namespace SharedDigits

open Finset
noncomputable section

def lx (a b c d : ℤ) : Fin 7 → ℤ :=
  ![a+d, c+d, a, d, a+b, c-a, b-d]

def ry (e f g h : ℝ) : Fin 7 → ℝ :=
  ![e+h, e, f-h, g-e, h, e+f, g+h]

def mask : Bool → Bool → Fin 7 → ℝ
  | false, false => ![1, 0, 0, 1, -1, 0, 1]
  | false, true  => ![0, 0, 1, 0, 1, 0, 0]
  | true, false  => ![0, 1, 0, 1, 0, 0, 0]
  | true, true   => ![1, -1, 1, 0, 0, 1, 0]

theorem seven (x : Bool → Bool → ℤ) (y : Bool → Bool → ℝ) (i j : Bool) :
    (∑ l, (lx (x false false) (x false true) (x true false) (x true true) l : ℝ) *
       ry (y false false) (y false true) (y true false) (y true true) l * mask i j l) =
      ∑ k, (x i k : ℝ) * y k j := by
  cases i <;> cases j <;>
    simp [lx, ry, mask, Fin.sum_univ_succ, Fintype.sum_bool] <;> ring

theorem lx_bound {b : ℤ} (x : Bool → Bool → ℤ) (hx : ∀ i j, |x i j| ≤ b) (l : Fin 7) :
    |lx (x false false) (x false true) (x true false) (x true true) l| ≤ 2*b := by
  simp_rw [abs_le] at hx ⊢
  have ha := hx false false
  have hb := hx false true
  have hc := hx true false
  have hd := hx true true
  fin_cases l <;> simp [lx] <;> omega

structure Scheme (I L : Type) [Fintype I] [Fintype L] where
  left : (I → I → ℤ) → L → ℤ
  right : (I → I → ℝ) → L → ℝ
  out : L → I → I → ℝ
  bound : ∀ (x : I → I → ℤ) (b : ℤ), (∀ i j, |x i j| ≤ b) →
    ∀ l, |left x l| ≤ (Fintype.card I : ℤ)*b
  correct : ∀ (x : I → I → ℤ) (y : I → I → ℝ) (i j : I),
    (∑ l, (left x l : ℝ) * right y l * out l i j) =
    ∑ k, (x i k : ℝ) * y k j

variable {I L : Type} [Fintype I] [Fintype L]

def xpart (x : Bool × I → Bool × I → ℤ) (l : Fin 7) (i j : I) : ℤ :=
  lx (x (false, i) (false, j)) (x (false, i) (true, j))
     (x (true, i) (false, j)) (x (true, i) (true, j)) l

def ypart (y : Bool × I → Bool × I → ℝ) (l : Fin 7) (i j : I) : ℝ :=
  ry (y (false, i) (false, j)) (y (false, i) (true, j))
     (y (true, i) (false, j)) (y (true, i) (true, j)) l

def double (s : Scheme I L) : Scheme (Bool × I) (Fin 7 × L) where
  left x l := s.left (xpart x l.1) l.2
  right y l := s.right (ypart y l.1) l.2
  out l i j := s.out l.2 i.2 j.2 * mask i.1 j.1 l.1
  bound := by
    rintro x b hx ⟨l, a⟩
    have hb : ∀ i j, |xpart x l i j| ≤ 2*b := fun i j =>
      lx_bound (fun v w => x (v,i) (w,j)) (fun v w => hx (v,i) (w,j)) l
    refine (s.bound _ _ hb a).trans ?_
    simp only [Fintype.card_prod, Fintype.card_bool, Nat.cast_mul, Nat.cast_ofNat]
    exact le_of_eq (by ring)
  correct := by
    rintro x y ⟨v, i⟩ ⟨w, j⟩
    rw [Fintype.sum_prod_type, Fintype.sum_prod_type_right]
    calc
      _ = ∑ l : Fin 7, (∑ k, (xpart x l i k : ℝ) * ypart y l k j) * mask v w l := by
        apply sum_congr rfl
        intro l _
        rw [← s.correct]
        simp only [sum_mul, mul_assoc]
      _ = _ := by
        simp_rw [sum_mul]
        rw [sum_comm]
        exact sum_congr rfl fun k _ =>
          seven (fun a b => x (a,i) (b,k)) (fun a b => y (a,k) (b,j)) v w

theorem schemes (m : ℕ) :
    ∃ (I L : Type) (_ : Fintype I) (_ : Fintype L),
    Fintype.card I = 2^m ∧ Fintype.card L = 7^m ∧ Nonempty (Scheme I L) := by
  induction m with
  | zero =>
    refine ⟨Unit, Unit, inferInstance, inferInstance, by simp, by simp,
      ⟨⟨fun x _ => x () (), fun y _ => y () (), fun _ _ _ => 1, ?_, ?_⟩⟩⟩
    · intro x b hx l
      simpa using hx () ()
    · rintro x y ⟨⟩ ⟨⟩
      simp
  | succ m ih =>
    obtain ⟨J, K, _, _, hi, hl, ⟨s⟩⟩ := ih
    exact ⟨Bool × J, Fin 7 × K, inferInstance, inferInstance,
      by simp [hi, pow_succ', mul_comm], by simp [hl, pow_succ', mul_comm], ⟨double s⟩⟩

#print axioms schemes


theorem radix (t : ℕ) (ht : 0 < t) (n x : ℕ) (hx : x < t^n) :
    ∃ d : Fin n → ℕ, (∀ k, d k < t) ∧ ∑ k, d k * t^(k.val) = x := by
  induction n generalizing x with
  | zero =>
    simp only [pow_zero] at hx
    exact ⟨fun _ => 0, fun _ => ht, by simp [show x = 0 by omega]⟩
  | succ n ih =>
    rw [pow_succ'] at hx
    obtain ⟨d, hd, he⟩ := ih (x/t) (Nat.div_lt_of_lt_mul hx)
    refine ⟨Fin.cons (α := fun _ => ℕ) (x%t) d, ?_, ?_⟩
    · intro k
      refine Fin.cases ?_ (fun j => ?_) k
      · simpa using Nat.mod_lt x ht
      · simpa using hd j
    · rw [Fin.sum_univ_succ]
      simp only [Fin.cons_zero, Fin.val_zero, pow_zero, mul_one, Fin.cons_succ, Fin.val_succ,
        pow_succ, ← mul_assoc, ← sum_mul, he]
      rw [Nat.mul_comm (x/t) t, Nat.mod_add_div]

def code (b : ℕ) (x : ℤ) : Fin (2*b+1) :=
  ⟨min (x+b).toNat (2*b), by omega⟩

def decode {b : ℕ} (v : Fin (2*b+1)) : ℤ := (v.val : ℤ) - b

theorem decode_code {b : ℕ} {x : ℤ} (h : |x| ≤ (b : ℤ)) : decode (code b x) = x := by
  rw [abs_le] at h
  simp only [decode, code]
  omega

/-- One index per slot, selected without the output number. The coordinates i,j
    refer to an arbitrary entry of W, and e to an output of W^T a. -/
def CommonList (u slots storage : ℕ) : Prop :=
  ∃ (T B : Type) (_ : Fintype T) (_ : Fintype B),
    Fintype.card T = slots ∧ Fintype.card (T × B) = storage ∧
    ∃ (D : T × B → Fin u → Fin u → ℝ)
      (pick : (Fin u → Fin (u^4)) → T → B) (coeff : T → Fin u → ℝ),
      ∀ (a : Fin u → Fin (u^4)) (e i j : Fin u),
        (∑ l : T, coeff l e * D (l, pick a l) i j) =
        if j = e then ((a i).val : ℝ) else 0

theorem common {u P Q g t : ℕ} (hu : 0 < u) (ht : 0 < t) (htI : Fintype.card I = t)
    (ha : u^4 ≤ t^t) (hp : u ≤ P * (t*g)) (hq : u ≤ Q*t) (s : Scheme I L) :
    CommonList u (P * Q * Fintype.card L) (P * Q * Fintype.card L * (2*t^2+1)^g) := by
  classical
  letI : Nonempty (Fin u) := ⟨⟨0, hu⟩⟩
  obtain ⟨row⟩ : Nonempty (Fin u ↪ Fin P × I × Fin g) :=
    Function.Embedding.nonempty_of_card_le (by simpa [htI] using hp)
  obtain ⟨col⟩ : Nonempty (Fin u ↪ Fin Q × I) :=
    Function.Embedding.nonempty_of_card_le (by simpa [htI] using hq)
  let idx := Fintype.equivFinOfCardEq htI
  choose digit low expansion using fun x : Fin (u^4) => radix t ht t x.val (lt_of_lt_of_le x.isLt ha)
  -- Unused rows may copy any valid query row. We only inspect rows in the image.
  let X (a : Fin u → Fin (u^4)) (p : Fin P) (r : Fin g) (i k : I) : ℤ :=
    digit (a (Function.invFun row (p,i,r))) (idx k)
  let Y (q : Fin Q) (e : Fin u) (k j : I) : ℝ :=
    if (q,j) = col e then (t : ℝ)^(idx k).val else 0
  have bx (a p r i k) : |X a p r i k| ≤ (t : ℤ) := by
    simpa [X] using (Nat.le_of_lt (low (a (Function.invFun row (p,i,r))) (idx k)))
  have bl (a p r l) : |s.left (X a p r) l| ≤ ((t^2 : ℕ) : ℤ) := by
    simpa [htI, pow_two] using s.bound _ _ (bx a p r) l
  let D (d : (Fin P × Fin Q × L) × (Fin g → Fin (2*t^2+1))) (i j : Fin u) : ℝ :=
    if (row i).1 = d.1.1 then
      if (col j).1 = d.1.2.1 then
        (decode (d.2 (row i).2.2) : ℝ) * s.out d.1.2.2 (row i).2.1 (col j).2
      else 0
    else 0
  let pick (a : Fin u → Fin (u^4)) (l : Fin P × Fin Q × L) (r : Fin g) :=
    code (t^2) (s.left (X a l.1 r) l.2.2)
  let coeff (l : Fin P × Fin Q × L) (e : Fin u) := s.right (Y l.2.1 e) l.2.2
  refine ⟨Fin P × Fin Q × L, Fin g → Fin (2*t^2+1), inferInstance, inferInstance,
    by simp [mul_assoc], by simp [Fintype.card_fun, mul_assoc], D, pick, coeff, ?_⟩
  intro a e i j
  rw [Fintype.sum_prod_type, sum_eq_single (row i).1]
  · rw [Fintype.sum_prod_type, sum_eq_single (col j).1]
    · calc
        _ = ∑ l, (s.left (X a (row i).1 (row i).2.2) l : ℝ) *
              s.right (Y (col j).1 e) l * s.out l (row i).2.1 (col j).2 := by
          apply sum_congr rfl
          intro l _
          simp only [D, pick, coeff, if_true, decode_code (bl _ _ _ _)]
          ring
        _ = _ := by
          rw [s.correct]
          simp only [X, Function.leftInverse_invFun row.injective i, Y, Prod.mk.eta,
            col.injective.eq_iff]
          split
          next =>
            have he : ∑ k : I, digit (a i) (idx k) * t^(idx k).val = (a i).val :=
              (idx.sum_comp (fun k => digit (a i) k * t^k.val)).trans (expansion (a i))
            exact_mod_cast he
          next => simp
    · intro q _ hn
      simp [D, Ne.symm hn]
    · simp
  · intro p _ hn
    simp [D, Ne.symm hn]
  · simp

theorem tables {u P Q g m : ℕ} (hu : 0 < u)
    (ha : u^4 ≤ (2^m)^(2^m)) (hp : u ≤ P * (2^m*g)) (hq : u ≤ Q*2^m) :
    CommonList u (P*Q*7^m) (P*Q*7^m*(2*(2^m)^2+1)^g) := by
  obtain ⟨I', L', _, _, hi, hl, ⟨s⟩⟩ := schemes m
  simpa only [hl] using common hu (by simp) hi ha hp hq s

#print axioms tables

theorem rate (m : ℕ) : (7+m)*7^m ≤ 7*8^m := by
  induction m with
  | zero => decide
  | succ m ih =>
    calc
      _ = (56+7*m)*7^m := by rw [pow_succ]; ring
      _ ≤ (56+8*m)*7^m := Nat.mul_le_mul_right _ (by omega)
      _ = ((7+m)*7^m)*8 := by ring
      _ ≤ (7*8^m)*8 := Nat.mul_le_mul_right _ ih
      _ = _ := by rw [pow_succ]; ring

theorem saving {m R : ℕ} (h : 112*R ≤ m) : R*16*7^m < 8^m := by
  apply (Nat.mul_lt_mul_left (by decide : 0 < 7)).mp
  calc
    _ = 112*R*7^m := by ring
    _ < (7+m)*7^m := Nat.mul_lt_mul_of_pos_right (by omega) (Nat.pow_pos (by decide))
    _ ≤ _ := rate m

theorem witness (R U m t g : ℕ) (htm : t = 2^m) (ht : t = 16*g)
    (hg : 0 < g) (hU : U ≤ t) (hR : 112*(R+1) ≤ m) :
    ∃ u s b : ℕ, 2 ≤ u ∧ U ≤ u ∧ b ≤ u^3 ∧ R*s < u^2 ∧ CommonList u s b := by
  let u := t^(4*g)
  let P := 16*t^(4*g-2)
  let Q := t^(4*g-1)
  let n := P*Q*7^m
  have ht2 : 2 ≤ t := by omega
  have htu : t ≤ u := Nat.le_self_pow (by omega) t
  have hu : 0 < u := by omega
  have hku := hU.trans htu
  have hrad : u^4 = t^t := by
    calc
      _ = t^(4*g*4) := (Nat.pow_mul t (4*g) 4).symm
      _ = t^t := congrArg (fun e : ℕ => t^e) (by omega)
  have hp : P * (t*g) = u := by
    calc
      _ = t^(4*g-2) * (t*(16*g)) := by dsimp [P]; ring
      _ = t^(4*g-2) * t^2 := by rw [← ht, pow_two]
      _ = u := by rw [← pow_add, Nat.sub_add_cancel (by omega : 2 ≤ 4*g)]
  have hq : Q * t = u := by
    dsimp [Q, u]
    rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ 4*g)]
  have htab : (2*t^2+1)^g ≤ u := by
    have h2 : 4 ≤ t^2 := Nat.pow_le_pow_left ht2 2
    have h4 : 4*t^2 ≤ t^4 := by
      rw [show 4 = 2+2 from rfl, pow_add]
      exact Nat.mul_le_mul_right _ h2
    calc
      _ ≤ (t^4)^g := Nat.pow_le_pow_left (by omega) g
      _ = u := (Nat.pow_mul t 4 g).symm
  have hn : (R+1)*n < u^2 := by
    have hr : (R+1)*16*7^m < t^3 := by
      rw [show t^3 = 8^m by
        rw [htm, ← pow_mul, Nat.mul_comm m, pow_mul]
        rfl]
      exact saving hR
    apply (Nat.mul_lt_mul_right (Nat.pow_pos (by omega : t > 0) : 0 < t^3)).mp
    have he : n*t^3 = u^2 * (16*7^m) := by
      calc
        _ = (P * (t*g)) * (Q*t) * (16*7^m) := by dsimp [n]; rw [ht]; ring
        _ = _ := by rw [hp, hq, pow_two]
    rw [mul_assoc, he, ← mul_assoc, mul_comm (R+1), mul_assoc, ← mul_assoc (R+1)]
    exact Nat.mul_lt_mul_of_pos_left hr (Nat.pow_pos hu)
  have hs : n ≤ u^2 := (Nat.le_mul_of_pos_left n (Nat.succ_pos R)).trans hn.le
  refine ⟨u, n, n*(2*t^2+1)^g, ht2.trans htu, hku, ?_, ?_, ?_⟩
  · rw [pow_succ]
    exact Nat.mul_le_mul hs htab
  · exact lt_of_le_of_lt (Nat.mul_le_mul_right n (Nat.le_succ R)) hn
  · rw [htm] at hrad hp hq ⊢
    exact tables (m := m) (P := P) (Q := Q) (g := g) hu hrad.le hp.ge hq.ge

/-- An unbounded family meeting the cubic cap and beating any constant fraction
    of quadratic access. R and U are respectively a reciprocal and a threshold. -/
theorem beats (R U : ℕ) :
    ∃ u s b : ℕ, 2 ≤ u ∧ U ≤ u ∧ b ≤ u^3 ∧ R*s < u^2 ∧ CommonList u s b := by
  let k := U + 112*(R+1)
  let m := k+4
  let g := 2^k
  let t := 2^m
  have ht : t = 16*g := by dsimp [t, m, g]; rw [pow_add]; ring
  have hk : k < g := Nat.lt_two_pow_self
  exact witness R U m t g rfl ht (by omega) (by omega) (by omega)

#print axioms beats

/-- For any positive real candidate constant and any threshold, there is an
    allowed dictionary and a single small list per query, exact on every W. -/
theorem below (ε : ℝ) (hε : 0 < ε) (U : ℕ) :
    ∃ (u : ℕ) (T B : Type) (_ : Fintype T) (_ : Fintype B),
    2 ≤ u ∧ U ≤ u ∧ Fintype.card (T × B) ≤ u^3 ∧
    (Fintype.card T : ℝ) < ε*(u : ℝ)^2 ∧
    ∃ (D : T × B → Fin u → Fin u → ℝ)
      (pick : (Fin u → Fin (u^4)) → T → B) (coeff : T → Fin u → ℝ),
      ∀ (a : Fin u → Fin (u^4)) (W : Fin u → Fin u → ℝ) (e : Fin u),
        (∑ l : T, coeff l e * (∑ i, ∑ j, D (l, pick a l) i j * W i j)) =
        ∑ i, ((a i).val : ℝ) * W i e := by
  obtain ⟨r, hr⟩ := exists_nat_one_div_lt hε
  obtain ⟨u, n, b, hu, hU, hb, hn, T, B, _, _, nt, nb, D, pick, coeff, he⟩ :=
    beats (r+1) U
  refine ⟨u, T, B, inferInstance, inferInstance, hu, hU, nb.trans_le hb, ?_,
    D, pick, coeff, ?_⟩
  · rw [nt]
    have hr0 : 0 < (r : ℝ)+1 := add_pos_of_nonneg_of_pos (Nat.cast_nonneg _) zero_lt_one
    have hr1 := (div_lt_iff₀ hr0).mp hr
    by_contra h
    apply not_lt_of_ge (mul_le_mul_of_nonneg_left (le_of_not_gt h) hr0.le)
    calc
      _ < (u : ℝ)^2 := by exact_mod_cast hn
      _ = 1 * (u : ℝ)^2 := (one_mul _).symm
      _ ≤ ε*((r : ℝ)+1)*(u : ℝ)^2 := mul_le_mul_of_nonneg_right hr1.le (sq_nonneg _)
      _ = _ := by ring
  · intro a W e
    simp_rw [mul_sum, ← mul_assoc]
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    rw [sum_comm]
    simp_rw [← sum_mul, he]
    simp

#print axioms below

end
end SharedDigits
