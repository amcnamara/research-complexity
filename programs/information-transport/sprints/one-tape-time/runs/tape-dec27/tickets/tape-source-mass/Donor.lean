import Specialize

/-!
Combine the numerical bound and the weighted estimate on the fixed donor.
The hypotheses on A express that a component machine recognizes exactly
its deadline language. The finite control includes the clock.
-/
namespace Transport
open Adaptive Finset
open scoped Classical
noncomputable section
variable {Ω Q : Type} [Fintype Ω] [Fintype Q] {N n L k H : ℕ}

theorem sized (hn : 8 ≤ n) (lo : 65536*n ≤ k) (kn : k ≤ N)
    (time : 65536*n*L ≤ N*k) :
    10*bill N n L k ≤ 3*N ∧
    extra N n L k H*k ≤ 83 * scale N n L k * (H+k) :=
  priceRate hn (by omega) kn (scaleFits hn lo kn time).2 (balance hn lo kn time)

theorem clockSpace (hn : 8 ≤ n) (lo : 65536*n ≤ k) (kn : k ≤ 2^n)
    (time : 65536*n*L ≤ 2^n*k) (q : Fintype.card Q ≤ 2^n) :
    Width (Q × Fin (L+1)) (L+2^n) (2^n) (11*scale (2^n) n L k) (3*n) := by
  have lim := (scaleFits hn lo kn time).2
  let N := 2^n
  have big : 3 ≤ N := by unfold N; omega
  have tl : 65536*L ≤ N*N :=
    (Nat.mul_le_mul_right L (show 65536 ≤ 65536*n by omega)).trans
      (time.trans (Nat.mul_le_mul_left N kn))
  have sq := Nat.mul_le_mul_left N big
  have cube := Nat.mul_le_mul_left (N*N) big
  have e : 2^(3*n) = N*(N*N) := by rw [pow_mul']; unfold N; ring
  constructor <;> rw [e]
  · rw [Fintype.card_prod,Fintype.card_fin]
    exact Nat.mul_le_mul q (by omega)
  · change L+N+1 ≤ N*(N*N)
    rw [mul_comm N (N*N)]
    omega
  · change N+1 ≤ N*(N*N)
    rw [mul_comm N (N*N)]
    omega
  · rw [mul_comm N (N*N)]
    have u : k ≤ N := kn
    omega
  · rw [mul_comm N (N*N)]
    omega

theorem donorError (n m L : ℕ) (hn : 8 ≤ n) (h : Window (2^n) n m)
    (time : 65536*n*L ≤ 2^n*chunk n m)
    (D : Basis (Fin n) Bit (GaloisField 2 n)) (gen : GaloisField 2 n)
    (basis : ∀ i, D i = gen ^ (i : Fin n).val) (q : Fintype.card Q ≤ 2^n)
    (M : Ω → Machine (Q × Fin (L+1))) (A : Ω → Finset (Word (2^n)))
    (paths : ∀ r y, y ∈ A r → fast (M r) L y)
    (closed : ∀ r y, accepts (M r) y → y ∈ A r)
    (w : Ω → ℝ) (pos : ∀ r, 0 ≤ w r) (unit : ∑ r, w r = 1)
    (ρ : ℝ) (nn : 0 ≤ ρ)
    (cap : ∀ y, y ∉ yes (ordinary n) m → ∑ r ∈ univ.filter (fun r => y ∈ A r), w r ≤ ρ) :
    let X : Seed n m → Word (2^n) := rowTable D (Nat.pow_log_le_self 2 h.1.ne')
    let k := chunk n m
    let E := extra (2^n) n L k (catalogue m)
    (∀ s, X s ∈ yes (ordinary n) m) ∧
    E*k ≤ 83*scale (2^n) n L k*(catalogue m+k) ∧
    (∑ r, w r * (#{s | X s ∈ A r} : ℝ)) * 2^(128*n) ≤
      (Fintype.card (Seed n m) : ℝ) * (1 + 2^(2+E) * ρ * 2^(128*n)) := by
  intro X k E
  obtain ⟨lo,kn,_⟩ := timeRange hn h
  obtain ⟨size,ub⟩ := catSize hn h
  obtain ⟨cost,rate⟩ := sized (H := catalogue m) hn lo kn time
  have fit : bill (2^n) n L k + catalogue m < 2^n := by
    change 10*bill (2^n) n L k ≤ 3*2^n at cost
    have c : 64*(3*n*m) ≤ 3*2^n := by linarith only [h.2.2]
    have : 0 < 2^n := by positivity
    omega
  obtain ⟨gp,gn,_⟩ := logBudget h
  obtain ⟨_,_,room,_⟩ := rowParams h hn gp gn
  let K := Nat.log 2 (roundCount n m) * roundCount n m
  have capRows : 2*k ≤ K * 2^(Nat.log 2 n) := by
    unfold k chunk K
    omega
  have pn := Nat.pow_log_le_self 2 h.1.ne'
  have rp : 0 < roundCount n m := lt_of_lt_of_le (by omega) (manyBlocks h)
  have sz : 64*n^2*roundCount n m ≤ m := Nat.mul_div_le _ _
  refine ⟨smallRows basis pn gn (Nat.pow_log_le_self 2 rp.ne') sz,rate,?_⟩
  have wid := clockSpace hn lo kn time q
  have bp : 0 < 11 * scale (2^n) n L k := by unfold scale; positivity
  have costBound : loss (L+2^n) (2^n) (11*scale (2^n) n L k) k (3*n) (128*n)
      ≤ bill (2^n) n L k := le_rfl
  have spread : rowSpread X (2^(Nat.log 2 n)) K (Fintype.card (Seed n m)) :=
    rowIndependent D pn K
  have kp : 0 < k := by unfold k; omega
  apply (errorBound wid bp kp size (by positivity) pn capRows spread costBound fit M
    paths closed pos unit nn cap).trans
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  apply add_le_add_left
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  exact mul_le_mul_of_nonneg_right (inflateLe n _) nn

end
end Transport

#print axioms Transport.clockSpace
#print axioms Transport.donorError
