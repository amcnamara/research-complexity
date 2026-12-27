import Distribution

/-!
Uses the unmodified Adaptive modules at Khanukov v1.0.1.
See source.md for the replay and the distinction between the two deadlines.
-/

namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section

/-- An additive encoding followed by an injective relabeling has equal nonempty
fibers. Consequently a tail bound on seeds holds on distinct outputs as well. -/
theorem imageTail {S A Y : Type} [DecidableEq Y] [Fintype S] [AddCommGroup S] [AddCommGroup A]
    (X : S → Y) (encode : Y → A) (inj : Function.Injective encode)
    (add : ∀ x y, encode (X (x + y)) = encode (X x) + encode (X y))
    (E : Y → Prop) (m : ℕ) (few : #{s | E (X s)} * m ≤ Fintype.card S) :
    #{y ∈ univ.image X | E y} * m ≤ (univ.image X).card := by
  let f (y : Y) := #{s | X s = y}
  have shift (a b : S) : f (X a) ≤ f (X b) := by
    refine card_le_card_of_injOn (fun x => x + (b-a)) ?_ ?_
    · intro x hx
      refine mem_filter.mpr ⟨mem_univ _, inj ?_⟩
      rw [add, (mem_filter.mp hx).2, ← add, add_comm a, sub_add_cancel]
    · exact fun _ _ _ _ eq => add_right_cancel eq
  have pos : 0 < f (X 0) :=
    card_pos.mpr ⟨0, mem_filter.mpr ⟨mem_univ _,rfl⟩⟩
  have count (t : Finset Y) (sub : t ⊆ univ.image X) :
      #{s | X s ∈ t} = t.card * f (X 0) := by
    rw [← sum_card_fiberwise_eq_card_filter univ t X]
    calc
      _ = ∑ _y ∈ t, f (X 0) := by
        apply sum_congr rfl
        intro y hy
        obtain ⟨a, _, rfl⟩ := mem_image.mp (sub hy)
        exact le_antisymm (shift a 0) (shift 0 a)
      _ = _ := by simp
  have mem (s : S) : X s ∈ univ.image X := mem_image_of_mem _ (mem_univ _)
  have all := count (univ.image X) (Subset.refl _)
  have bad := count ((univ.image X).filter E) (filter_subset _ _)
  simp [mem] at all
  simp only [mem_filter, mem, true_and] at bad
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [mul_right_comm, ← bad, ← all]
  exact few

/-- Spend the available counting loss on a variable exponent. -/
theorem lossBudget {N n b L D : ℕ} (hn : 0 < n) (nd : n ≤ D)
    (fit : 4096*D ≤ b) (bn : b ≤ N) (time : 4096*D*L ≤ N*b) :
    2 * loss (L+N) N b (16*b) (3*n) (128*D) < N := by
  let u := (L+N)/b
  let v := N/(16*b)
  have rawU : u*b ≤ L+N := Nat.div_mul_le_self _ _
  have rawV : v*(16*b) ≤ N := Nat.div_mul_le_self _ _
  have du : 4096*D*u ≤ 2*N := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < b by omega)
    linarith only [Nat.mul_le_mul_left (4096*D) rawU, time, Nat.mul_le_mul_right N fit]
  have dv : 4096*D*v ≤ N := by
    linarith only [rawV, Nat.mul_le_mul_right v fit, Nat.zero_le (v*b)]
  change 2*((6*(3*n)+128*D)+(11*(3*n)+128*D)*(2*(u+v))+(3*n+b)*(2*v)) < N
  linarith only [hn, nd, fit, bn, du, dv, rawV, Nat.mul_le_mul_right u nd,
    Nat.mul_le_mul_right v nd]

/-- Keep the actual number of states in the width hypothesis. The set A
can be any sparse superset of the accepted language at this length. -/
theorem sparseTail {n b L D P K : ℕ} {Q S : Type} [Fintype Q] [Fintype S]
    (M : Machine Q) (X : S → Word (2^n)) (A : Finset (Word (2^n)))
    (hn : 0 < n) (nd : n ≤ D) (fit : 4096*D ≤ b) (bn : b ≤ 2^n)
    (time : 4096*D*L ≤ 2^n*b) (q : Fintype.card Q ≤ 2^(3*n))
    (small : A.card ≤ 2^(2^n / 2)) (sound : ∀ y, accepts M y → y ∈ A)
    (pp : 0 < P) (pn : P ≤ n) (cap : 32*b ≤ K*P)
    (sp : rowSpread X P K (Fintype.card S)) :
    #{s | fast M L (X s)} * 2^(128*D) ≤ Fintype.card S := by
  let N := 2^n
  have big : 3 ≤ N := by unfold N; omega
  have lt : L ≤ N*N :=
    (Nat.le_mul_of_pos_left L (show 0 < 4096*D by omega)).trans
      (time.trans (Nat.mul_le_mul_left N bn))
  have tall : L+N+1 ≤ 2^(3*n) := by
    rw [pow_mul']
    change L+N+1 ≤ N^3
    linarith only [lt, big, Nat.mul_le_mul_left N big, Nat.mul_le_mul_left (N*N) big]
  have width : Width Q (L+2^n) (2^n) b (3*n) := by
    unfold N at *
    exact ⟨q, tall, by omega, by omega, by omega⟩
  have bp : 0 < b := by omega
  apply rowTail width bp (by positivity : 0 < 16*b) sound pp pn
    (by linarith only [cap] : 2*(16*b) ≤ K*P) sp
  apply lt_of_le_of_lt (Nat.mul_le_mul_right _ small)
  rw [← pow_add]
  apply Nat.pow_lt_pow_right (by decide)
  have := lossBudget hn nd fit bn time
  omega

/-- The coefficient map of WordSource.lean is additive after reading the
Boolean symbols as elements of the two-element field. -/
theorem distinctRows {n p k : ℕ} {F : Type} [Field F] [Fintype F] [Algebra Bit F]
    (B : Basis (Fin n) Bit F) (pn : 2^p ≤ n)
    (E : Word (2^n) → Prop) (m : ℕ)
    (few : #{s : Fin k → F | E (rowTable B pn s)} * m ≤ Fintype.card (Fin k → F)) :
    #{y ∈ univ.image (rowTable (k := k) B pn) | E y} * m ≤
      (univ.image (rowTable (k := k) B pn)).card := by
  let toBits : Word (2^n) → Wire (2^n) := fun y i => bit (y i)
  apply imageTail (rowTable B pn) toBits _ _ E m few
  · intro y z eq
    funext i
    simpa only [toBits, read_bit] using congrArg readBit (congrFun eq i)
  · intro a c
    funext i
    simp only [toBits, rowTable, bit_read, evalPlus, map_add, Pi.add_apply]

/-- A single set of distinct YES tables before both the budget and machine.
The input length, threshold and power basis determine the construction. -/
theorem distinctSource (n m : ℕ) (hn : 8 ≤ n)
    (lo : 2097152*n^3 ≤ m) (hi : 64*n*m ≤ 2^n)
    (B : Basis (Fin n) Bit (GaloisField 2 n)) (u : GaloisField 2 n)
    (basis : ∀ i, B i = u ^ (i : Fin n).val) :
    let b := rowWidth n m (Nat.log 2 (roundCount n m))
    let X : Seed n m → Word (2^n) := rowTable B
      (Nat.pow_log_le_self 2 (show n ≠ 0 by omega))
    let I := univ.image X
    I.Nonempty ∧ I ⊆ yes (ordinary n) m ∧
    ∀ (D L : ℕ), n ≤ D → 4096*D ≤ b → 4096*D*L ≤ 2^n*b →
      ∀ (Q : Type) [Fintype Q] (M : Machine Q), Fintype.card Q ≤ 2^(3*n) →
        ∀ A : Finset (Word (2^n)), A.card ≤ 2^(2^n / 2) →
          (∀ y, accepts M y → y ∈ A) →
          #{s | fast M L (X s)} * 2^(128*D) ≤ Fintype.card (Seed n m) ∧
          #{y ∈ I | fast M L y} * 2^(128*D) ≤ I.card := by
  have w : Window (2^n) n m := ⟨by omega,lo,hi⟩
  obtain ⟨gp,gn,_⟩ := logBudget w
  obtain ⟨_,bm,cap,_⟩ := rowParams w hn gp gn
  have pn := Nat.pow_log_le_self 2 w.1.ne'
  have rp : 0 < roundCount n m :=
    lt_of_lt_of_le (by have := w.1; positivity) (manyBlocks w)
  have sz : 64*n^2*roundCount n m ≤ m := by
    exact (mul_comm _ _).le.trans (Nat.div_mul_le_self _ _)
  have bn := bm.trans ((Nat.le_mul_of_pos_left m
    (show 0 < 64*n by omega)).trans hi)
  let k := Nat.log 2 (roundCount n m) * roundCount n m
  intro b X I
  refine ⟨image_nonempty.mpr univ_nonempty, ?_, ?_⟩
  · intro y hy
    obtain ⟨s,_,rfl⟩ := mem_image.mp hy
    exact smallRows basis pn gn (Nat.pow_log_le_self 2 rp.ne') sz s
  · intro D L nd fit time Q fq M q A small sound
    have few := sparseTail M (rowTable (k := k) B pn) A w.1 nd fit bn time q
      small sound (by positivity) pn cap (rowIndependent B pn k)
    exact ⟨few, distinctRows B pn (fast M L) _ few⟩

end
end Transport

#print axioms Adaptive.universalSource
#print axioms Transport.imageTail
#print axioms Transport.lossBudget
#print axioms Transport.sparseTail
#print axioms Transport.distinctRows
#print axioms Transport.distinctSource
